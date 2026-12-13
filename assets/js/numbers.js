/* Shared number and ingredient-line parsing for the calculators (browser and Node).
   Rule: never guess. Anything unclear is reported instead of being calculated. */
(function (global) {
  'use strict';

  // Arabic-Indic (U+0660–0669) and Eastern Arabic-Indic (U+06F0–06F9) digits, one character for one character
  function digits(s) {
    return String(s).replace(/[٠-٩۰-۹]/g, function (c) {
      var n = c.charCodeAt(0);
      return String(n - (n >= 0x06F0 ? 0x06F0 : 0x0660));
    });
  }

  var FRACTIONS = { '½': 0.5, '¼': 0.25, '¾': 0.75, '⅓': 1 / 3, '⅔': 2 / 3, '⅛': 0.125 };

  // -> {value: n} or {error: 'empty' | 'invalid' | 'ambiguous' | 'negative'}
  function parseNumber(input, opts) {
    var s = digits(input).replace(/[‎‏؜]/g, '').trim(), sign = 1, m;
    if (!s) return { error: 'empty' };
    if (/^[-−]/.test(s)) {
      if (!(opts && opts.negative)) return { error: 'negative' };
      sign = -1; s = s.slice(1).trim();
    }
    s = s.replace(/٫/g, '.');                                   // Arabic decimal separator
    if (/^\d{1,3}(٬\d{3})+(\.\d+)?$/.test(s)) s = s.replace(/٬/g, '');  // Arabic thousands separator
    s = s.replace(/،/g, ',');                                   // Arabic comma typed as a separator

    var v = null;
    if ((m = s.match(/^(\d+)?\s*([½¼¾⅓⅔⅛])$/))) v = (m[1] ? Number(m[1]) : 0) + FRACTIONS[m[2]];
    else if ((m = s.match(/^(?:(\d+)\s+)?(\d+)\/(\d+)$/))) {
      if (Number(m[3]) === 0) return { error: 'invalid' };
      v = (m[1] ? Number(m[1]) : 0) + Number(m[2]) / Number(m[3]);
    }
    else if (/^(\d+(\.\d+)?|\.\d+)$/.test(s)) v = Number(s);
    else if (/^\d{1,3}(,\d{3}){2,}$/.test(s) || /^\d{1,3}(,\d{3})+\.\d+$/.test(s)) v = Number(s.replace(/,/g, ''));
    else if (/^\d{1,3}(\.\d{3})+,\d+$/.test(s)) v = Number(s.replace(/\./g, '').replace(',', '.'));
    else if (/^[1-9]\d{0,2},\d{3}$/.test(s)) return { error: 'ambiguous' };   // 1,500: fifteen hundred or one and a half?
    else if (/^\d+,\d+$/.test(s)) v = Number(s.replace(',', '.'));
    else return { error: 'invalid' };
    return { value: sign * v };
  }

  // Longest spellings first, so that "kg" is not read as "g"
  var UNITS = ('fluid ounces|fluid ounce|fl oz|fl. oz|tablespoons|tablespoon|teaspoons|teaspoon|kilograms|kilogram|millilitres|milliliters|millilitre|milliliter|' +
    'kilos|kilo|grams|gram|litres|liters|litre|liter|ounces|ounce|pounds|pound|pinches|pinch|cloves|clove|pieces|piece|bunches|bunch|sprigs|sprig|leaves|leaf|cans|can|cups|cup|' +
    'tbsp|tbs|tsp|pcs|pc|lbs|lb|kgs|kg|gms|gm|gr|mg|ml|cl|oz|lt|g|l|' +
    'ملعقة صغيرة|ملعقة كبيرة|ملاعق صغيرة|ملاعق كبيرة|ملعقة طعام|ملعقة شاي|ملعقة|ملاعق|م\\.ص|م\\.ك|م ص|م ك|' +
    'كيلوجرام|كيلوغرام|كيلو جرام|كيلو غرام|كيلو|كجم|كغم|كغ|ملليلتر|مليلتر|ملليتر|ملل|ملي|مل|سنتيلتر|سل|لترات|ليتر|لتر|ملليجرام|ملجم|ملغ|مجم|جرامات|غرامات|جرام|غرام|جم|غم|غ|' +
    'أوقية|أونصة|اونصة|رطل|أرطال|أكواب|اكواب|كوب|رشة|رشات|فصوص|فص|حبات|حبة|قطع|قطعة|ربطات|ربطة|حزمة|حزم|عيدان|عود|أوراق|ورقة|علب|علبة').split('|');
  var UNIT_RE = new RegExp('^\\s*(?:' + UNITS.join('|') + ')(?![\\p{L}\\p{N}])', 'iu');

  // Amounts written as words next to a figure ("2 cups and a half") cannot be scaled safely
  var WORDS = /(\band\s+(a\s+)?(half|quarter|third)\b|(^|\s)(و\s?(نصف|نص|ربع|ثلث)|إلا\s+(ربع|ثلث)|الا\s+(ربع|ثلث))(?=\s|$))/i;

  var NUM = /(?:\d+\s+\d+\/\d+|\d+\s*[½¼¾⅓⅔⅛]|[½¼¾⅓⅔⅛]|\d+(?:[.,\/٫٬،]\d+)*|\.\d+)/g;

  // -> {ok:true, before, qty, after} or {ok:false, reason}
  function parseLine(line) {
    var s = digits(line).replace(/[‎‏؜]/g, '').trim().replace(/[.;،,]+$/, '').trim();
    var found = [], m;
    NUM.lastIndex = 0;
    while ((m = NUM.exec(s))) {
      var head = s.slice(0, m.index), tail = s.slice(m.index + m[0].length);
      if (/[\p{L}\p{N}]$/u.test(head) && !/^[½¼¾⅓⅔⅛]/.test(m[0])) continue;   // part of a name, e.g. T55
      if (/\p{L}-$/u.test(head)) continue;                                     // e.g. type-00
      if (/^\s*[%٪]/.test(tail)) continue;                                     // percentage in a name, e.g. cream 35%
      found.push({ text: m[0], at: m.index });
    }
    if (!found.length) return { ok: false, reason: 'noqty' };
    if (found.length > 1) return { ok: false, reason: 'multi' };
    var f = found[0], before = s.slice(0, f.at), after = s.slice(f.at + f.text.length);
    if (/[-−]\s*$/.test(before) && !/\p{L}\s+[-–]\s+$/u.test(before)) return { ok: false, reason: 'negative' };
    if (WORDS.test(s)) return { ok: false, reason: 'words' };
    var n = parseNumber(f.text);
    if (n.error) return { ok: false, reason: n.error };
    if (!(n.value > 0)) return { ok: false, reason: 'zero' };
    var name = before.replace(/[\s:,\-–=×x*]+$/i, '').trim();
    var rest = after.trim();
    if (rest && !UNIT_RE.test(after)) {
      if (name) return { ok: false, reason: 'unit' };                          // "Onion 2 heads"
      if (/^[^\s,.)(]/.test(after)) return { ok: false, reason: 'unit' };      // "3x eggs"
    }
    return { ok: true, before: name, qty: n.value, after: rest };
  }

  function format(x) {
    var r = Math.round(x * 1000) / 1000;
    return String(r === 0 && x > 0 ? Number(x.toPrecision(3)) : r);
  }

  var REASONS = {
    noqty: ['no quantity found', 'لم يتم العثور على كمية'],
    multi: ['more than one number: keep one quantity per line', 'أكثر من رقم: اكتب كمية واحدة في كل سطر'],
    unit: ['unit not recognised', 'وحدة غير معروفة'],
    words: ['part of the amount is written in words', 'جزء من الكمية مكتوب بالحروف'],
    ambiguous: ['unclear comma: write 1500 or 1.5', 'فاصلة ملتبسة: اكتب 1500 أو 1.5'],
    negative: ['negative quantities are not allowed', 'لا تقبل الكميات السالبة'],
    zero: ['quantity must be above zero', 'يجب أن تكون الكمية أكبر من صفر'],
    invalid: ['number not understood', 'رقم غير مفهوم'],
    empty: ['enter a number', 'أدخل رقمًا']
  };

  var api = { digits: digits, parseNumber: parseNumber, parseLine: parseLine, format: format, REASONS: REASONS };
  if (typeof module !== 'undefined' && module.exports) { module.exports = api; return; }
  global.CASNum = api;

  // Browser only: show why a numeric field cannot be used. Fields carry data-num (and data-neg if negatives are valid).
  function check(el) {
    var res = parseNumber(el.value, { negative: el.hasAttribute('data-neg') });
    var bad = res.error && res.error !== 'empty';
    var note = el.nextElementSibling && el.nextElementSibling.classList.contains('numwarn') ? el.nextElementSibling : null;
    if (!bad) { el.removeAttribute('aria-invalid'); if (note) note.remove(); return; }
    el.setAttribute('aria-invalid', 'true');
    if (!note) { note = document.createElement('span'); note.className = 'numwarn'; note.setAttribute('role', 'alert'); el.after(note); }
    note.textContent = '⚠ ' + REASONS[res.error][document.documentElement.dataset.lang === 'ar' ? 1 : 0];
  }
  document.addEventListener('input', function (e) { if (e.target.hasAttribute && e.target.hasAttribute('data-num')) check(e.target); }, true);
  document.addEventListener('langchange', function () { document.querySelectorAll('[data-num][aria-invalid]').forEach(check); });
  api.check = check;
  // value of a numeric field, NaN when it is empty or unusable
  api.field = function (el) { var r = parseNumber(el.value, { negative: el.hasAttribute('data-neg') }); return r.error ? NaN : r.value; };
})(typeof window !== 'undefined' ? window : this);
