# Real Supabase integration checks — NOT RUN

Nothing here has been run against a real Supabase project. `tests/haccp-central.e2e.js` uses a **simulated**
transport (real PostgreSQL rules, fake Auth/PostgREST) and is not a substitute.

`tests/supabase-real-selftest.js` runs `run.mjs` against a local emulator. It proves only that the script
works, not how Supabase behaves.

## Preparing a disposable project (never production)
1. Create an empty project. Disable public sign-ups. Enable TOTP MFA.
2. Create `public.admin_roles (user_id uuid primary key, role text not null)` with RLS (the site already has it in production).
3. Apply every file in `supabase/migrations/` in name order.
4. Create four users (employee, supervisor, Food Safety Manager, auditor). Enrol TOTP for the last three and keep each base32 secret.
5. As the owner: one property, one outlet, activate the four profiles, add their memberships.
6. Set the variables listed at the top of `run.mjs`, `HACCP_TEST_CONFIRM=disposable-non-production`, and run
   `node tests/supabase-real/run.mjs`.
7. Delete the project afterwards.

Also check by hand: the page `haccp-central.html` (sign-in, offline queue, two devices), `FORCE ROW LEVEL SECURITY`
behaviour of the `postgres` role, and `tools/haccp_anchor.sh` / `haccp_offsite.sh` with the project's connection string.
