# Supabase setup (owner instructions)

**Status: the repository contains the HACCP schema and a security-hardening review branch. The branch has not been applied to the real Supabase project, and the website connection is not yet verified. Do not treat this as production-ready.** Nothing here contains credentials.

## What only you can do (about 15 minutes, works from a phone browser)
1. Go to supabase.com, sign in, and create a **new project** (choose a region close to the hotel; keep the database password in your password manager; never send it to anyone, including me).
2. **Authentication → Providers → Email:** turn **off** "Allow new users to sign up" (accounts are created only by invitation). Turn on "Confirm email".
3. **Authentication → Multi-factor:** enable TOTP (authenticator app). Owner, Food Safety Manager and Administrator sessions require MFA (`aal2`); the database refuses their actions without it.
4. **SQL Editor:** do not run the migrations until the review branch is approved and the existing project schema has been reconciled. The reviewed sequence is migrations `01` through `06`; migration `06` is a hardening follow-up, not a substitute for checking which earlier migrations have already been applied. Never rerun an already-applied migration blindly.
5. **Create yourself:** Authentication → Users → Add user (your email). Then in the SQL editor run, replacing the email:
   ```sql
   update public.profiles set active = true, full_name = 'Chef Ahmed Shokry'
   where id = (select id from auth.users where email = 'YOUR-EMAIL');
   insert into public.owners (user_id) select id from auth.users where email = 'YOUR-EMAIL';
   ```
   (If the update is refused by the activation guard, run the three statements as one script from the SQL editor, which runs as the project owner.) Then enrol your authenticator app on first sign-in.
6. Send me **only** two public values from Project Settings → API: the **Project URL** and the **anon (publishable) key**. The `service_role` / secret key must never be sent, committed or put in the site.

## What I will do after step 6 (not done yet)
- Add the exact project origin to `connect-src` in `vercel.json` (approved on 18 Dec), keeping every other header; test preview and production separately.
- Build the sign-in, record, dashboard and owner pages against the verified connection.
- Re-run the database tests against your real project (the local tests cannot prove behaviours that differ on Supabase: the `auth.users` trigger permission, the `aal` claim name, PostgREST role switching).

## Testing status
`supabase/tests/00_stub_supabase.sql` is a disposable test-only Supabase `auth` stand-in and must never be run on a real project. `supabase/tests/10_rls_workflow_test.sql` covers workflow/RLS behaviour; `supabase/tests/20_security_regression_test.sql` checks function and table privileges after migrations 01–06. These tests have not been executed as part of this security-hardening branch. A successful SQL editor run or a written test file is not evidence that the full suite passed. Run them only in a disposable local PostgreSQL/Supabase-compatible environment before considering deployment.

## Backups and retention (to be confirmed on your plan)
- Supabase's backup features depend on the plan. I have not verified what the free plan includes today: check Database → Backups in your dashboard and treat the free plan as a pilot.
- Records are never deleted by the application (void instead). `properties.retention_years` (default 5) is a policy value for a future archival job, not an automatic purge. Legal retention periods for Egypt/UAE are **not verified** and must come from the applicable regulation or your legal adviser.
- Recommended before real hotel data: a scheduled encrypted `pg_dump` kept outside Supabase (the connection string would live in a CI secret, never in the repo), plus a restore drill.


## Security-hardening review branch

The branch `haccp-security-hardening` contains reviewed edits to migrations 02–04 and a new migration 06. It narrows HACCP function/table privilege changes, blocks direct API execution of internal trigger/version/sequence routines, and adds a per-record version-chain verifier. It also includes a regression test for API-role privileges and preservation of the existing knowledge-library grants.

**Important unresolved integration checks before production:**
- Reconcile the HACCP `public.owners` table with the existing `public.admin_roles` owner model. Do not insert a second owner identity or assume the two models are interchangeable.
- Verify actual grants and RLS policies on `knowledge_articles`, `knowledge_categories`, and `admin_roles` in the existing Supabase project. Migration 06 restores the expected API grants after the earlier broad revoke, but the policies remain the row-level security boundary.
- Confirm whether TOTP enrolment and AAL2 are actually active for the owner account; enabling MFA in project settings alone does not prove the current session has AAL2.
- Check migration history before applying anything. If migration 02 or later has already run, edits to those historical files will not be replayed by Supabase; use the new follow-up migration only after validating the live schema.
- Do not send database passwords, service-role keys, or secret keys in chat or commit them to the repository.
