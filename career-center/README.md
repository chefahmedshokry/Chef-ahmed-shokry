# Chef Career Center — free CV builder for chefs (Phase 3)

Self-contained module in `career-center/`. The site links to it from the homepage and page headers (approved by the owner, 14 December 2026).

## What it does

| Area | Detail |
|---|---|
| Steps | Target, personal, summary, experience, skills, education, extras, review, with a progress bar |
| Templates | Executive Luxury, Modern Hospitality, Professional Classic, Minimal International, Elegant Two-Column |
| Positions | Nine targets. Each sets the section order, a suggested template and suggested wording. No content is added |
| Sections | Personal details, headline, summary, jobs (responsibilities and achievements), specialisations, kitchen sections, leadership, food safety and HACCP, education, certifications, languages, awards, references |
| Writing assistant | Offline, rule based (not AI): summary draft from entered facts, safer openings, common spelling slips in English and Arabic, achievement builder. Nothing changes until applied |
| PDF | Browser "Print → Save as PDF": A4, page-number footer, Arabic font bundled (`fonts/`, DejaVu, see licence) |
| Privacy | No upload; saving on the device is opt-in; backup file; delete everything. Free, no accounts or payments |

Data saved by the first release opens unchanged (templates `accent` and `compact` map to Modern and Minimal).

## Optional AI integration (not included)

Full grammar correction and free rewriting would need a language model. A paid API is deliberately not used. If it is ever added it should be opt-in, show exactly what text is sent, keep the API key on a server (never in this public repository), and keep the rule that no facts are invented.

## Run and test

    python3 -m http.server 8000        # from the repository root, then open /career-center/
    node --test career-center/tests/model.test.js
    node career-center/tests/cv.e2e.js [--shots DIR]     # needs Playwright and poppler-utils

## ATS and accessibility

- Real text, standard headings, no tables, images, icons or letter spacing in the CV.
- Two-Column can be read in the wrong order by automated systems (seen with `pdftotext`); use a single-column template for portals.
- Every field has a label, errors are announced, steps are keyboard operable, the page direction follows the language.

## Known limitations

- Arabic PDF text extraction is unreliable: lam-alef and some diacritics come out reordered. The page looks right, but software may misread it. Prefer the English CV for online portals.
- No commercial applicant tracking system was tested.
- Tested only in Chromium with emulated phone sizes. Not tested on real iPhone or Android devices, Safari, Firefox, a screen reader or a physical printer.
- The page-number footer needs a browser that supports CSS page margin boxes (recent Chrome and Edge); others print without it.
- Spelling help covers a short list of common slips; it is not a grammar checker.
- No photo, cover letter or Word export; jobs sort by date; sections cannot be dragged into another order.
- Arabic interface wording has had no independent editorial review.


## Phase 5 – Cover Letter Builder (in development)

A bilingual, browser-only cover-letter drafting tool is being introduced at `cover-letter.html`.

- English and Arabic interface and letter templates.
- Uses only facts entered by the chef; it does not invent employers, qualifications, dates, or results.
- Drafts remain editable before copying, downloading as UTF-8 text, or printing to PDF.
- Optional local saving uses browser `localStorage`; nothing is uploaded and no account is required.
- This first increment does **not** implement cloud accounts or synchronization. Those require a separately reviewed backend and explicit consent.
- Do not use the optional local save on a shared/public device. Browser storage can be cleared by the user or browser.

The builder is an initial Phase 5 increment and must pass manual and automated checks before merge or production deployment.


## Phase 5B – Interview Preparation

A bilingual, browser-only interview practice tool is available at `interview-prep.html`.

- 20 role-filtered questions across culinary technique, food safety/HACCP, leadership, operations/cost, and behavioural interviews.
- English and Arabic question wording, with coaching prompts to help structure evidence-based answers.
- User-written answers and self-assessed readiness are optional and saved locally only when the user opts in.
- Export answers as JSON; print a preparation sheet; clear locally stored answers.
- No account, network requests, paid API, or AI-generated claims. Users are instructed to use only verifiable personal experience.

## Phase 5C – Job Application Tracker

A bilingual, browser-only job application tracker is available at `job-tracker.html`.

- Record employer, target position, location, application date, status, follow-up/interview date, contact, source and notes.
- Filter by status and search by employer or position; see totals, active applications, interviews, offers, acceptances and follow-ups due.
- Edit and delete individual records; export/import a JSON backup and download a CSV for spreadsheets.
- Optional local saving uses browser `localStorage`; no account, network request, server upload or paid API is required.
- Records are kept on the current browser/device only. Export a backup before clearing browser data or moving to another device.
- Do not store passwords, passport details or other sensitive identity documents in this tool.


## Phase 5D – Chef Job Opportunities

A bilingual, browser-only directory is available at `job-opportunities.html`.

- Curated links to official hotel career pages and established hospitality/job-search platforms.
- Search by employer, keyword, region and source type.
- Includes recruitment-scam prevention guidance and links to CV, cover letter, interview preparation and job tracking tools.
- This is a directory, not a live vacancy feed; users must confirm availability and apply through the employer's official process.
- External links open separately; no account, tracking backend, server upload or paid API is used by this page.
