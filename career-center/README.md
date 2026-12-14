# Chef Career Center — free CV builder for chefs (Phase 3)

Isolated module. Nothing outside `career-center/` changes, and the main site does not link to it yet.

## Implementation plan

| Part | Decision |
|---|---|
| Files | `index.html`, `cv.css`, `js/i18n.js` (texts), `js/model.js` (data, validation, CV outline), `js/app.js` (screen) |
| Dependencies | None. No build step, no libraries, no network requests (enforced by a page CSP: `connect-src 'none'`) |
| Languages | Interface language and CV language are chosen separately. The Arabic and English CV are two independent versions; details can be copied from one to the other. Nothing is machine-translated |
| Templates | Classic, Accent, Compact. All single column, real text, standard headings, no photo, tables, icons or graphics |
| Content | Personal details, summary, employment with achievements (hotel/restaurant fields), skills, certifications, education, languages |
| PDF | The browser's own "Print → Save as PDF", with a print stylesheet that prints only the CV |
| Privacy | Data lives in the open tab. Saving on the device is off until the chef ticks it. JSON export/import for backup. Delete-everything button |
| Cost | Free. No accounts, payments, ads or locked features |
| Tests | `tests/model.test.js` (Node), `tests/cv.e2e.js` (Playwright, Chromium) |
| Out of scope | Job listings, recruitment, coaching, integration into the main website, deployment |

## Run

    python3 -m http.server 8000        # from the repository root
    # open http://localhost:8000/career-center/

## Test

    node --test career-center/tests/model.test.js
    node career-center/tests/cv.e2e.js

## Test results (14 December 2026, Chromium)

- Module: 9 of 9 model tests, 238 of 238 browser checks (English and Arabic at 320, 390 and 1280 px; print/PDF; saving, backup and deletion; hostile input; blocked storage; no network requests carrying CV data).
- Existing site suite, run with this module present: links 1,332, technical 978, search/reading state 252, navigation and calculators with 0 failures.
- Two existing checks fail on a clean copy of `main` (cd527f6) as well, without this module: the content test `each of the 20 cuisine recipes has its own control point` (CUI-003), and 5 of 50 content snapshots. They belong to the Phase 2 audit and were not touched.

## Known limitations

- Arabic PDF text extraction is unreliable: `pdftotext` returns some letter pairs (lam-alef) and diacritics out of order, so an applicant tracking system may misread an Arabic PDF. Prefer the English CV, or the text download, for automated portals.
- "ATS-friendly" describes the layout. No commercial applicant tracking system has been used to test it.
- Tested in Chromium only. Not tested: Safari, Firefox, real phones, screen readers, a physical printer.
- PDF export depends on the browser's print window; browsers inside other apps may not open it.
- Saving on the device uses browser storage, which the browser may clear. The backup file is the lasting copy.
- No photo, no cover letter, no Word export, no reordering of entries or sections (jobs sort by date).
- Nothing is translated or spell-checked. Arabic interface text has had no independent editorial review.
- The page is marked `noindex` and the main site does not link to it, pending approval.
