-- Defense-in-depth: restrictive write guards prevent any additional permissive
-- policy from bypassing the owner + AAL2 requirements on the knowledge tables.
-- These guards affect mutations only; public published-content SELECT policies stay unchanged.
-- This migration is independent of the unapproved HACCP migrations.

begin;

-- Idempotent rollout: the equivalent policies may already exist because this
-- migration's SQL was applied manually to the live project before migration tracking.
drop policy if exists "AAL2 owner write guard - articles insert" on public.knowledge_articles;
drop policy if exists "AAL2 owner write guard - articles update" on public.knowledge_articles;
drop policy if exists "AAL2 owner write guard - articles delete" on public.knowledge_articles;
drop policy if exists "AAL2 owner write guard - categories insert" on public.knowledge_categories;
drop policy if exists "AAL2 owner write guard - categories update" on public.knowledge_categories;
drop policy if exists "AAL2 owner write guard - categories delete" on public.knowledge_categories;

-- Articles: INSERT
create policy "AAL2 owner write guard - articles insert"
on public.knowledge_articles
as restrictive
for insert
to authenticated
with check (
  (select auth.jwt() ->> 'aal') = 'aal2'
  and (select exists (
    select 1
    from public.admin_roles
    where admin_roles.user_id = (select auth.uid())
      and admin_roles.role = 'owner'
  ))
);

-- Articles: UPDATE
create policy "AAL2 owner write guard - articles update"
on public.knowledge_articles
as restrictive
for update
to authenticated
using (
  (select auth.jwt() ->> 'aal') = 'aal2'
  and (select exists (
    select 1
    from public.admin_roles
    where admin_roles.user_id = (select auth.uid())
      and admin_roles.role = 'owner'
  ))
)
with check (
  (select auth.jwt() ->> 'aal') = 'aal2'
  and (select exists (
    select 1
    from public.admin_roles
    where admin_roles.user_id = (select auth.uid())
      and admin_roles.role = 'owner'
  ))
);

-- Articles: DELETE
create policy "AAL2 owner write guard - articles delete"
on public.knowledge_articles
as restrictive
for delete
to authenticated
using (
  (select auth.jwt() ->> 'aal') = 'aal2'
  and (select exists (
    select 1
    from public.admin_roles
    where admin_roles.user_id = (select auth.uid())
      and admin_roles.role = 'owner'
  ))
);

-- Categories: INSERT
create policy "AAL2 owner write guard - categories insert"
on public.knowledge_categories
as restrictive
for insert
to authenticated
with check (
  (select auth.jwt() ->> 'aal') = 'aal2'
  and (select exists (
    select 1
    from public.admin_roles
    where admin_roles.user_id = (select auth.uid())
      and admin_roles.role = 'owner'
  ))
);

-- Categories: UPDATE
create policy "AAL2 owner write guard - categories update"
on public.knowledge_categories
as restrictive
for update
to authenticated
using (
  (select auth.jwt() ->> 'aal') = 'aal2'
  and (select exists (
    select 1
    from public.admin_roles
    where admin_roles.user_id = (select auth.uid())
      and admin_roles.role = 'owner'
  ))
)
with check (
  (select auth.jwt() ->> 'aal') = 'aal2'
  and (select exists (
    select 1
    from public.admin_roles
    where admin_roles.user_id = (select auth.uid())
      and admin_roles.role = 'owner'
  ))
);

-- Categories: DELETE
create policy "AAL2 owner write guard - categories delete"
on public.knowledge_categories
as restrictive
for delete
to authenticated
using (
  (select auth.jwt() ->> 'aal') = 'aal2'
  and (select exists (
    select 1
    from public.admin_roles
    where admin_roles.user_id = (select auth.uid())
      and admin_roles.role = 'owner'
  ))
);

commit;
