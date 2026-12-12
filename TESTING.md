# Testing report — Batch 1 (12 December 2026)

Tested in Chromium (Playwright), from local files, at 1280 px and 360 px, English and Arabic.

Passed:
- 8 lessons present in both languages; data identical to the original except one typo fix.
- 12 sauce chapters identical to the original.
- All HTML pages: no horizontal overflow; correct RTL/LTR; no other-language text showing on new pages.
- Internal links and anchors; deep links to a lesson and a chapter.
- Language choice remembered between pages.
- Search in English and Arabic; calculators including invalid input; recipe scaling and costing; quiz scoring.
- Single-recipe print view; no console errors or failed requests.

NOT tested:
- The live Vercel site (could not be opened) and the deployment itself.
- Safari, Firefox, real phones, screen readers, a physical printer, formal contrast audit.
- Recipes have not been kitchen-tested. Arabic and English have had no independent editorial review.

Known limitations:
- New pages use the dark charcoal/green theme from the brief; the two original pages keep their light cream theme.
- The original pages still build their content with JavaScript, which is weaker for search engines.
- The sauces references have not been re-verified.
