# Owner authentication and dashboard

## Authentication
- `login.html`: email/password sign-in.
- `setup-mfa.html`: TOTP enrolment and verification.
- `verify-mfa.html`: challenge/verify for an enrolled TOTP factor.
- `shared.js`: Supabase client and owner/AAL2 guard.
- `config.js`: public project URL and publishable key only.

## Dashboard foundation
- `owner.html`: protected owner access page.
- `dashboard.html`: owner-only overview, live read-only counts for the existing `knowledge_articles` and `knowledge_categories` tables, and links to public workspaces.
- `dashboard.css`: responsive green-and-gold administration UI.

The first dashboard increment is intentionally read-only. It does not write to the database, alter grants or RLS, publish site content, or expose HACCP operations. The live HACCP migrations are not assumed to be installed. Content editing, draft/version workflow, audit views, settings and staff-role management require separate schema and policy verification before implementation.

## Security
- Every dashboard load calls `requireOwnerAal2`: authenticated user, current AAL2 session and existing `public.admin_roles.role='owner'` row are required.
- The dashboard uses only the public Supabase publishable key.
- No service-role key, secret key, database password or TOTP secret belongs in the repository.
- Database read access remains governed by the existing RLS policies. The browser UI is not an authorization boundary.

## Verified authentication scope
The owner previously completed live email/password sign-in, TOTP enrolment, sign-out/sign-in, MFA challenge and AAL2 owner-role verification. This does not imply that future dashboard modules or HACCP migrations have been tested against the live project.

## Session lifecycle and troubleshooting
- Sessions live in the browser's `localStorage` under the library's default key (`sb-<project-ref>-auth-token`). Storage is **per origin**: a session created on `https://chef-ahmed-shokry.vercel.app` does not exist on a Vercel/Netlify preview URL, another domain, or `http` vs `https`. Open the editor on the origin where you signed in.
- `getClient()` returns one client per page. `requireOwnerAal2` (in `session-guard.js`) awaits client initialisation, then session, then server verification (`getUser`), AAL2 and the `admin_roles` owner row. Failures carry a `code`: `NO_SESSION`, `SESSION_REJECTED`, `AUTH_UNREACHABLE`, `MFA_REQUIRED`, `NOT_OWNER`, `ROLE_CHECK_FAILED`.
- Sign out uses `scope: "local"`. The library default (`global`) ends every session of the owner on every browser, including production.
- The editor never shows a number or "No records found" unless the query succeeded. Failed queries show the database error code; blocked access shows `—`. The collapsible *Connection diagnostics* panel lists origin, storage availability, stored-session key *names*, session/AAL state and per-table query results. It never contains tokens, e-mail addresses or user ids.
- `supabase-js` is pinned to an exact version in `auth/shared.js` (`https://esm.sh/@supabase/supabase-js@2.117.3`), the only place it is imported. Upgrade deliberately: change that one URL, run all tests, and confirm a signed-in browser still restores its session (the storage key must stay the library default). `tests/dependency-pin.test.js` fails if a floating version, a custom storage key or a secret-like value appears. Transitive dependencies are resolved by esm.sh from the pinned package's own declared versions; vendoring the bundle would remove that last third-party runtime dependency.
- `verify-mfa.html` and `setup-mfa.html` use the same `requireSession` classification as the owner pages (no session / rejected / auth service unreachable), shown through `showFailure`.
- Bilingual guard messages are rendered as two spans: `lang="en" dir="ltr"` and `lang="ar" dir="rtl"`.

## Tests
- `node --test tests/session-guard.test.js` — guard/query/diagnostics logic with fake clients.
- `node --test tests/dependency-pin.test.js` — exact-version pin, default storage key, no secrets, CSP origins.
- `node tests/auth-ui.e2e.js` — real pages in Chromium with a stubbed Supabase library; no network, writes forbidden. Covers missing, revoked, AAL1, AAL2 owner, non-owner, query-error, empty, outage-and-retry and sign-out-while-open cases.
