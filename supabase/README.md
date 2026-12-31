# Supabase setup (owner instructions)

> **Status (31 Dec 2026):** this file is a design or older description, not evidence of what works. Verified state and open items: `docs/haccp-hotel-grade.md`. It predates migrations 20261230–20261231, which change function signatures and roles.

**Status: the repository contains the HACCP schema and a security-hardening review branch. The branch has not been applied to the real Supabase project, and the website connection is not yet verified. Do not treat this as production-ready.** Nothing here contains credentials.

## What only you can do (about 15 minutes, works from a phone browser)
1. Use the existing Supabase project only after backing it up and completing the live-schema reconciliation below. Do **not** create a second project unless you explicitly choose to migrate the whole site.
2. **Authentication → Providers → Email:** turn **off** "Allow new users to sign up" (accounts are created only by invitation). Turn on "Confirm email".
3. **Authentication → Multi-factor:** enable TOTP (authenticator app). Owner, Food Safety Manager and Administrator sessions require MFA (`aal2`); the database refuses their actions without it.
4. **SQL Editor:** do not run the migrations until the review branch is approved and the existing project schema has been reconciled. The reviewed sequence is migrations `01` through `07`; migrations `06` and `07` are security-hardening follow-ups, not a substitute for checking which earlier migrations have already been applied. Never rerun an already-applied migration blindly.
5. **Create yourself:** Authentication → Users → Add user (your email). Then in the SQL editor run, replacing the email:
   ```sql
   update public.profiles set active = true, full_name = 'Chef Ahmed Shokry'
   where id = (select id from auth.users where email = 'YOUR-EMAIL');
   -- Your existing public.admin_roles row already grants the owner role; do not create another owner registry.
   ```
   (Run this only after the HACCP schema has been installed and confirm the profile row exists.) Then enrol your authenticator app and verify the session reaches AAL2.
6. Send me **only** two public values from Project Settings → API: the **Project URL** and the **anon (publishable) key**. The `service_role` / secret key must never be sent, committed or put in the site.

## What I will do after step 6 (not done yet)
- Add the exact project origin to `connect-src` in `vercel.json` (approved on 18 Dec), keeping every other header; test preview and production separately.
- Build the sign-in, record, dashboard and owner pages against the verified connection.
- Re-run the database tests against your real project (the local tests cannot prove behaviours that differ on Supabase: the `auth.users` trigger permission, the `aal` claim name, PostgREST role switching).

## Testing status
`supabase/tests/00_stub_supabase.sql` is a disposable test-only Supabase `auth` stand-in and must never be run on a real project. `supabase/tests/10_rls_workflow_test.sql` covers workflow/RLS behaviour; `supabase/tests/20_security_regression_test.sql` checks function and table privileges after migrations 01–07. The clean-main security review branch passed the disposable PostgreSQL suite on commit `954c166180dcfff0f391a5b94772750ddf487781` (GitHub Actions run #133, run ID `52161708715`); the test log reported 180 PASS and 0 FAIL/ERROR. This is not a live Supabase/PostgREST/MFA integration test.

## Backups and retention (to be confirmed on your plan)
- Supabase's backup features depend on the plan. I have not verified what the free plan includes today: check Database → Backups in your dashboard and treat the free plan as a pilot.
- Records are never deleted by the application (void instead). `properties.retention_years` (default 5) is a policy value for a future archival job, not an automatic purge. Legal retention periods for Egypt/UAE are **not verified** and must come from the applicable regulation or your legal adviser.
- Recommended before real hotel data: a scheduled encrypted `pg_dump` kept outside Supabase (the connection string would live in a CI secret, never in the repo), plus a restore drill.


## Security-hardening review branch

The branch `haccp-security-hardening` contains reviewed edits to migrations 02–04 and a new migration 06. It narrows HACCP function/table privilege changes, blocks direct API execution of internal trigger/version/sequence routines, adds a per-record version-chain verifier, and enforces outlet-scoped access including deactivation-aware record and corrective-action visibility. It also includes a regression test for API-role privileges and preservation of the existing knowledge-library grants.

**Important unresolved integration checks before production:**
- HACCP uses the existing `public.admin_roles` row as its sole owner identity source; owner-only operations additionally require an AAL2 session. No separate `public.owners` table is created.
- Verify actual grants and RLS policies on `knowledge_articles`, `knowledge_categories`, and `admin_roles` in the existing Supabase project. Migration 06 restores the expected API grants after the earlier broad revoke, but the policies remain the row-level security boundary.
- Confirm whether TOTP enrolment and AAL2 are actually active for the owner account; enabling MFA in project settings alone does not prove the current session has AAL2.
- Check migration history before applying anything. If migration 02 or later has already run, edits to those historical files will not be replayed by Supabase; use the new follow-up migration only after validating the live schema.
- Do not send database passwords, service-role keys, or secret keys in chat or commit them to the repository.
