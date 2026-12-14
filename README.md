# Chef Ahmed Shokry — The International Culinary Knowledge Library
موسوعة المعرفة الدولية في فنون الطهي

Static HTML, CSS and JavaScript. No framework, backend or external dependency. See PROGRESS.md for what is finished.

## Deploy (GitHub + Vercel)
1. Unzip.
2. In the GitHub repository choose **Add file → Upload files**, drag in the *contents* of the folder (keep `assets/` and `tools/`), then **Commit changes**.
3. Vercel redeploys automatically. No build command is needed.
4. Check the home page, Library Index, Stocks page and language button on your phone.

Upload `.vercelignore` and `vercel.json` too (your computer may hide the first): they keep development files private and set the security headers.
To undo, open Vercel → Deployments, pick the previous deployment and roll back.

## File tree
```
index.html                      original home page (small additions)
sauces-emulsions.html           original reference (small additions)
stocks-broths-consommes.html    Section 03 (generated)
soups-veloutes.html             Section 04 (generated)
meat-poultry-game.html          Section 05 (generated)
fish-seafood.html               Section 06 (generated)
vegetables-plant-based.html     Section 07 (generated)
rice-pasta-grains.html          Section 08 (generated)
garde-manger-cold-kitchen.html  Section 09 (generated)
bakery-bread-science.html       Section 10 (generated)
pastry-desserts-chocolate.html  Section 11 (generated)
modernist-cuisine.html          Section 12 (generated)
international-cuisines.html     Section 13 (generated)
kitchen-management-leadership.html  Section 16 (generated)
production-quality-systems.html Section 17 (generated)
cooking-fundamentals-advanced.html  Section 01 extension (generated)
sauces-advanced.html            Section 02 extension (generated)
glossary-documentation-assessment.html  Section 18 (generated)
food-safety-haccp.html          Section 14 (generated)
menu-engineering-costing.html   Section 15 (generated)
library.html                    18-section index (generated)
search.html                     search (generated)
tools.html                      calculators (generated)
404.html                        bilingual "page not found" page
sitemap.xml  robots.txt
vercel.json                     security headers; branches excluded from auto-deploy
.vercelignore  _config.yml      keep development files off Vercel and GitHub Pages
README.md  PROGRESS.md  TESTING.md
assets/og-image.png             social sharing preview
assets/js/numbers.js            number and ingredient-line parser (Arabic and English)
tools/cuisine_controls.py       control points of the 20 cuisine recipes
tests/                          regression tests (see Testing below)
assets/favicon.svg
assets/css/library.css
assets/css/dark.css             dark theme for the two original pages
assets/js/library.js            language, recipe scaling and costing, quiz, print
assets/js/tools.js              calculators
assets/js/sheets.js             editable forms, costing sheet, menu analyser
assets/js/search.js             search
assets/js/search-index.js       generated
tools/build.py                  page generator, including the recipe template
tools/lib.py                    page layout
tools/content_stocks.py         Section 03 text and recipes
tools/content_soups.py          Section 04
tools/content_meat.py           Section 05
tools/content_fish.py           Section 06
tools/content_vegetables.py     Section 07
tools/content_grains.py         Section 08
tools/content_garde.py          Section 09
tools/content_bakery.py         Section 10
tools/content_pastry.py         Section 11
tools/content_modernist.py      Section 12
tools/content_cuisines.py       Section 13 (with content_cuisines_world.py)
tools/content_management.py     Section 16
tools/content_production.py     Section 17
tools/content_fundamentals.py   Section 01 extension
tools/content_sauces.py         Section 02 extension
tools/content_glossary.py       Section 18
tools/recipe_kit.py             recipe helpers
tools/content_safety.py         Section 14
tools/content_costing.py        Section 15
tools/integrate.py              record of the batch 1 edits to the two original pages
```

## Editing content
Edit Sections 03–18 and the 01/02 extensions in `tools/content_*.py`, or lessons and chapters in the two original pages, then run `python3 tools/build.py` (Python 3.12+ and Node) to refresh pages and search.

## Testing
Needs Node and Playwright.
```
node --test tests/numbers.test.js tests/content.test.js
node tests/calculators.e2e.js
node tests/navigation.e2e.js
node tests/technical.e2e.js
node tests/snapshot.js
node tests/links.e2e.js
node --test tests/search.test.js
node tests/stage2.e2e.js
```
`snapshot.js` protects the content: it fails if any Arabic or English text, link or anchor differs from `tests/snapshots`. Run it with `--update` only after a content change has been approved.
