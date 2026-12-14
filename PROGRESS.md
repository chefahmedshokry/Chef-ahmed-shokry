# Progress log

| # | Section | Status |
|---|---------|--------|
| 01 | Cooking Fundamentals | Original 8 lessons preserved. Extension page (Batch 7): 7 chapters, 3 recipes, quiz, checklist |
| 02 | Sauces & Emulsions | Original 12 chapters preserved. Extension page (Batch 7): 6 chapters, 11 recipes, quiz, checklist, references |
| 03 | Stocks, Broths & Consommés | Written (Batch 1): 9 chapters, 8 recipes, quiz, practical checklist, references |
| 04 | Soups, Veloutés & Soup Design | Written (Batch 3): 7 chapters, 7 recipes, quiz, checklist |
| 05 | Meat, Poultry & Game | Written (Batch 3): 10 chapters, 5 recipes, quiz, checklist |
| 06 | Fish & Seafood | Written (Batch 3): 8 chapters, 5 recipes, quiz, checklist |
| 07 | Vegetables & Plant-Based | Written (Batch 4): 7 chapters, 4 recipes, quiz, checklist |
| 08 | Rice, Pasta & Grains | Written (Batch 4): 6 chapters, 5 recipes, quiz, checklist |
| 09 | Garde Manger & Cold Kitchen | Written (Batch 4): 7 chapters, 5 recipes, quiz, checklist |
| 10 | Bakery & Bread Science | Written (Batch 5): 7 chapters, 3 recipes, quiz, checklist |
| 11 | Pastry, Desserts & Chocolate | Written (Batch 5): 8 chapters, 4 recipes, quiz, checklist |
| 12 | Modernist Cuisine | Written (Batch 5): 6 chapters, 3 recipes, quiz, checklist |
| 13 | International Cuisines | Written (Batch 6): 21 chapters (method + 20 cuisines), 20 recipes, quiz, checklist |
| 14 | Food Safety, HACCP & Hygiene | Written (Batch 2): 11 chapters, 5 editable forms, quiz, checklist, references |
| 15 | Menu Engineering, Costing & Purchasing | Written (Batch 2): 11 chapters, costing sheet, menu analyser, 4 editable forms, quiz, checklist |
| 16 | Kitchen Management & Leadership | Written (Batch 6): 9 chapters, quiz, checklist |
| 17 | Production, Quality & Kitchen Systems | Written (Batch 6): 8 chapters, quiz, checklist |
| 18 | Glossary, Documentation & Assessment | Written (Batch 7): 8 glossaries, abbreviations, 13 editable forms, written, practical and competency assessments |

All 18 sections now have content.

Still open against the original brief:
- Not every topic carries all 25 content items; many are covered at overview level (the glossary is a core list, not an exhaustive dictionary).
- No photographs or diagrams of dishes or techniques.
- Recipes are not kitchen-tested; no independent Arabic/English or cultural review.

## Stage 3 — Food safety and HACCP content corrections (14 December 2026)

- Updated Section 14 source content to cite the FDA Food Code 2026 model code and its official summary; clarified that local adoption and the approved HACCP plan govern.
- Added 2026 guidance on written employee illness policies, cooling-method provisions and chemical sanitizer verification.
- Corrected recipe-specific controls for produce washing, intact lamb temperature verification and dried white beans.
- Updated the Fasolada method so a 10-minute pre-boil is not presented as a universal validated limit for all dried beans.
- Changes are on `phase-2` only. Generated HTML pages have not yet been rebuilt; browser, snapshot and regression tests remain pending. No merge or deployment has occurred.
- Added a manual GitHub Actions validation workflow at `.github/workflows/phase-2-validation.yml`. It rebuilds the site and runs unit/browser tests, compares snapshots without auto-updating them, and uploads the built site as a review artifact. It has not been run yet; no generated pages have been committed from this workflow.
