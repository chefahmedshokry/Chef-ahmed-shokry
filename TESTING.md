# Testing report — Batches 1 to 5 (13 December 2026)

Tested in Chromium (Playwright), from local files, at 1280 px and 360 px, English and Arabic.

Passed:
- 8 lessons and 12 sauce chapters identical to the originals (except one typo fix in Arabic lesson 08).
- All pages: no horizontal overflow; correct RTL/LTR.
- Internal links and anchors; deep links; language choice remembered.
- Search in English and Arabic.
- Calculators, recipe scaling and costing, costing sheet, menu engineering analyser.
- Editable forms: add row, CSV download (spreadsheet formulas neutralised), single-form print.
- Quizzes in Sections 03–12, 14 and 15; recipe costing in grams and millilitres.
- Text contrast (4.5:1) on opened lesson and chapter pages of the dark theme and on Sections 04–12, 14 and 15, excluding text over gradients.
- No console errors or failed requests.

NOT tested:
- The live Vercel site and the deployment itself.
- Safari, Firefox, real phones, screen readers, a physical printer.
- Recipes have not been kitchen-tested. Arabic and English have had no independent editorial review.

Known limitations:
- The original pages still build their content with JavaScript, which is weaker for search engines.
- The sauces references have not been re-verified.
- Books cited without links were not re-checked online.
