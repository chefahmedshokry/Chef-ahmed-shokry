# Supabase setup (owner instructions)

**Status: designed and tested on a local PostgreSQL 16 with a stand-in for Supabase's `auth` schema. It is NOT connected to any real Supabase project, and the site does not use it yet.** Nothing here contains credentials.

## What only you can do (about 15 minutes, works from a phone browser)
1. Go to supabase.com, sign in, and create a **new project** (choose a region close to the hotel; keep the database password in your password manager; never send it to anyone, including me).
2. **Authentication → Providers → Email:** turn **off** "Allow new users to sign up" (accounts are created only by invitation). Turn on "Confirm email".
3. **Authentication → Multi-factor:** enable TOTP (authenticator app). Owner, Food Safety Manager and Administrator sessions require MFA (`aal2`); the database refuses their actions without it.
4. **SQL Editor:** paste and run the five files in `supabase/migrations/` in order (names start with `20261218…01` to `…05`). Each should finish with "Success".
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

## Testing locally
`tools/test_supabase.sh` starts a throw-away PostgreSQL 15+, applies the migrations and runs `supabase/tests/10_rls_workflow_test.sql` (75 checks). `supabase/tests/00_stub_supabase.sql` is test-only and must never be run on a real project.

## Backups and retention (to be confirmed on your plan)
- Supabase's backup features depend on the plan. I have not verified what the free plan includes today: check Database → Backups in your dashboard and treat the free plan as a pilot.
- Records are never deleted by the application (void instead). `properties.retention_years` (default 5) is a policy value for a future archival job, not an automatic purge. Legal retention periods for Egypt/UAE are **not verified** and must come from the applicable regulation or your legal adviser.
- Recommended before real hotel data: a scheduled encrypted `pg_dump` kept outside Supabase (the connection string would live in a CI secret, never in the repo), plus a restore drill.
