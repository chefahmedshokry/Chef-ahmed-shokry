# Real Supabase integration checks — NOT RUN

Nothing here has been run against a real Supabase project. `tests/haccp-central.e2e.js` uses a **simulated**
transport (real PostgreSQL rules, fake Auth/PostgREST) and is not a substitute.

`tests/supabase-real-selftest.js` runs `run.mjs` against a local emulator. It proves only that the script
works, not how Supabase behaves.

The automated drill in `tests/supabase-stack/` does all of this itself; see `docs/ops/cloud-testing.md`.

## Preparing a disposable project (never production)
These steps were written from the SQL and **have not been run**.

1. Create an empty project. Disable public sign-ups. Enable TOTP MFA.
2. Create the site tables the migrations expect (production already has its own versions; never run this there):
   ```sql
   create table public.admin_roles (user_id uuid primary key, role text not null);
   create table public.knowledge_articles (id uuid primary key default gen_random_uuid(), status text not null default 'draft');
   create table public.knowledge_categories (id uuid primary key default gen_random_uuid(), is_published boolean not null default false);
   alter table public.admin_roles enable row level security;
   alter table public.knowledge_articles enable row level security;
   alter table public.knowledge_categories enable row level security;
   create policy "Users can read their own role" on public.admin_roles for select to authenticated using (user_id = auth.uid());
   create policy "Owners manage articles" on public.knowledge_articles for all to authenticated
     using (exists (select 1 from public.admin_roles a where a.user_id = auth.uid() and a.role = 'owner'))
     with check (exists (select 1 from public.admin_roles a where a.user_id = auth.uid() and a.role = 'owner'));
   create policy "Owners manage categories" on public.knowledge_categories for all to authenticated
     using (exists (select 1 from public.admin_roles a where a.user_id = auth.uid() and a.role = 'owner'))
     with check (exists (select 1 from public.admin_roles a where a.user_id = auth.uid() and a.role = 'owner'));
   grant select on public.admin_roles to authenticated;
   ```
3. Apply every file in `supabase/migrations/` in name order, each in its own transaction.
4. **After** the migrations, create five users: owner, employee, supervisor, Food Safety Manager, auditor.
5. Add the owner to `admin_roles`. The owner enrols TOTP at `auth/setup-mfa.html`, then activates accounts at
   `auth/staff-accounts.html`. Add one property, one outlet and the four memberships.
6. Staff enrol TOTP at `auth/staff-mfa.html`. Keep each base32 secret out of the repository.
7. Set the variables listed at the top of `run.mjs`, `HACCP_TEST_CONFIRM=disposable-non-production`, and run
   `node tests/supabase-real/run.mjs`.
8. Delete the project afterwards.

Also check by hand: the page `haccp-central.html` (sign-in, offline queue, two devices), `FORCE ROW LEVEL SECURITY`
behaviour of the `postgres` role, and `tools/haccp_anchor.sh` / `haccp_offsite.sh` with the project's connection string.
