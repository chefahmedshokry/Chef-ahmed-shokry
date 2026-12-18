# Full audit and implementation plan, 18 Dec 2026

Status: **audit and plan only. No site behaviour was changed in this branch.** Nothing here is merged or published.
Baseline: `main` at `33b4ada` (PRs #44, #45, #51-#55 merged; no open PRs).

## 1. What was actually inspected (this audit)

| Item | Result |
|---|---|
| Repository state | main = 33b4ada, 0 open PRs, working tree clean |
| Deployment | Vercel production deploy of main succeeded after the earlier build-rate-limit; GitHub Pages also deploys |
| CI on main | `build-and-validate` runs units, calculators, navigation, technical (1058), links (1476), stage2 (252), snapshots; last full local run on regenerated pages: 0 failures |
| Security headers (`vercel.json`, read only) | Site CSP: `default-src 'self'`, `script-src 'self' 'unsafe-inline'`, `connect-src 'self'`; Career Center CSP: `default-src 'none'`, `connect-src 'none'`, `script-src 'self'`; nosniff, Referrer-Policy, X-Frame-Options, Permissions-Policy present. No HSTS header set in the file (Vercel adds HSTS on its own domains; not verified here) |
| HACCP records page | `haccp-records.html`: 30 record types, bilingual, **browser localStorage only**, no login, no roles, no audit trail |
| Backend spec | `docs/haccp-enterprise-backend-spec.md` exists: design only, states that no backend is deployed |
| Owner admin dashboard | **Does not exist** in the repository |
| HACCP dashboard | **Does not exist** |
| Images without alt text | 0 across root pages |
| Sitemap | `haccp-records.html` is not listed (to verify and fix) |

Not executed in this audit: Career Center CV/PDF functional run, Lighthouse/performance, dependency vulnerability scan (no network for package tools), live production page fetches (the fetch tool only opens URLs the user supplies).

## 2. Gap list against the brief

### A. HACCP records (priority one)
Covered in the current page as record types: receiving, chiller/freezer, cooking, cooling, reheating, hot/cold holding, date marking, prep/thaw, allergen, cleaning, sanitiser, hygiene/illness, pest, calibration, traceability/recall, complaint, training, internal audit, corrective action/non-conformance, handover.
Gaps to verify one by one before claiming coverage (not yet done): opening/closing checklist, separate freezer log, dishwasher temperature, FIFO/FEFO rotation, cross-contamination checklist, product rejection, supplier evaluation, equipment maintenance, staff illness as its own register.
Seven principles: worked plan exists in the food-safety page; CCP vs PRP/OPRP decision logic to be checked against the page text.

### B. Persistent, secure storage (cannot be done in static files)
Browser storage is not a record system. Authentication, roles, audit trail, versioning, approval, backups and retention require a server-side database. The static site on Vercel cannot provide these. See section 4.

### C. Dashboards
HACCP dashboard (compliance, alerts, overdue, audit readiness) needs real data, so it depends on B. A client-only dashboard over localStorage would be misleading and is not recommended.

### D. Owner admin dashboard
Mandatory per brief. It cannot be secured as a static page: hiding a URL is not protection. Needs authentication on a server. Depends on B.

### E. Standards
FDA Food Code 2026 sections, Codex CXC 1-1969, WHO/FDA/USDA references already source-labelled (PRs #44, #45). Still open: ISO 22000:2018 and ISO/TS 22002 (paid standards, not readable here: reference by clause only if the owner supplies them), UAE requirements (not yet sourced), Egyptian NFSA technical limits (law verified, executive limits not). Temperature values across `tools/content_*.py` are consistent at 5 / 57 / 74 °C; the 60 °C value appears only as a labelled hotel practice. A full conflict scan is still to do.

### E2. Knowledge library
18 sections preserved and extended in earlier phases. Remaining items: sitemap coverage, duplicate-content scan, quiz answer re-verification (automated duplicate checks exist, correctness is not machine verifiable).

### F. Security / performance
`script-src 'unsafe-inline'` on the main site is required today by inline scripts; removing it means moving inline scripts to files (planned, medium risk). Any backend call from the browser needs a `connect-src` entry, which changes `vercel.json`.

## 3. Prioritised plan (each step = its own branch, PR and Preview, no merge without your approval of that PR)

1. **P0 Decision on infrastructure** (section 4). Blocks B, C, D.
2. **P1 Records completeness:** add the missing record types and per-type required fields/validation, tested with the realistic scenarios in the brief. Static, no backend needed. Independent of P0.
3. **P2 Standards conflict scan** and gap table (ISO/UAE marked "not verified" unless sources are provided).
4. **P3 Backend integration** after P0: schema, row-level security, auth, roles, audit log, exports, backups, retention, per `docs/haccp-enterprise-backend-spec.md`.
5. **P4 HACCP dashboard** on real data.
6. **P5 Owner dashboard** behind authentication.
7. **P6 Security hardening:** remove `unsafe-inline`, sitemap, accessibility and performance pass.
8. **P7 Career Center functional re-test** (CV edit/PDF/mobile/AR-EN). Career Center currently has `connect-src 'none'`, so it keeps data on the device; "securely handled" means local-only and must be stated as such.

## 4. Infrastructure requirements and the decision needed

Required: a managed PostgreSQL with authentication and row-level security, private object storage, scheduled encrypted backups, an HTTPS API under your control.
Practical options for a free-plan owner working from a phone:
- **Hosted Postgres + Auth service** (for example Supabase free tier): fastest, RLS and auth built in. You must create the project and keep the keys; the browser only ever gets the public anon key and RLS does the protection. Free tiers pause when idle and have limited backups, so they are suitable for a pilot, not a five-star property's official record system.
- **Own server/cloud account:** fully controlled, more work, costs money.
Either way, `vercel.json` needs a `connect-src` entry for the API origin (and the owner dashboard must live outside the Career Center CSP). Earlier you instructed that `vercel.json` and the security headers must not change without your approval; this plan needs that approval.

Secrets: none are to be committed. Keys go in Vercel environment variables or the provider dashboard.

## 5. Decisions needed from the owner
1. Which backend: hosted service (pilot) or your own server?
2. Approval to change `connect-src` in `vercel.json` for that API origin.
3. Approval to add new pages (HACCP dashboard, owner dashboard), since earlier you asked for no new top-level sections.
4. Do you hold ISO 22000 / ISO 22002 copies and any UAE or NFSA technical documents to cite?
