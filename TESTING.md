# Testing report — Batches 1 to 7 (13 December 2026)

Tested in Chromium (Playwright), from local files, at 1280 px and 360 px, English and Arabic.

Passed:
- 8 lessons and 12 sauce chapters identical to the originals (except one typo fix in Arabic lesson 08).
- All pages: no horizontal overflow; correct RTL/LTR.
- Internal links and anchors; deep links; language choice remembered.
- Search in English and Arabic.
- Calculators, recipe scaling and costing, costing sheet, menu engineering analyser.
- Editable forms: add row, CSV download (spreadsheet formulas neutralised), single-form print.
- Quizzes in Sections 03–18 and the 01/02 extensions; recipe costing in grams and millilitres.
- Text contrast (4.5:1) on opened lesson and chapter pages of the dark theme and on Sections 04–18 and the extensions, excluding text over gradients.
- No console errors or failed requests.

NOT tested:
- The live Vercel site and the deployment itself.
- Safari, Firefox, real phones, screen readers, a physical printer.
- Recipes have not been kitchen-tested. Arabic and English have had no independent editorial review.

Known limitations:
- The original pages still build their content with JavaScript, which is weaker for search engines.
- The references on the original sauces page have not been re-verified.
- Fixed in Batch 7: recipes in Sections 04–13 had shown the stock-making equipment and mise en place text.
- Books cited without links were not re-checked online.
