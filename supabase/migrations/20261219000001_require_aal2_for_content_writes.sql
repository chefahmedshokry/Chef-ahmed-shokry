-- Require an AAL2-authenticated owner session for all content writes.
-- Public SELECT policies remain unchanged.
-- This migration is intentionally separate from the uninstalled HACCP migrations.

begin;

alter policy "Owners manage articles"
on public.knowledge_articles
using (
  (auth.jwt() ->> 'aal') = 'aal2'
  and exists (
    select 1
    from public.admin_roles
    where admin_roles.user_id = auth.uid()
      and admin_roles.role = 'owner'
  )
)
with check (
  (auth.jwt() ->> 'aal') = 'aal2'
  and exists (
    select 1
    from public.admin_roles
    where admin_roles.user_id = auth.uid()
      and admin_roles.role = 'owner'
  )
);

alter policy "Owners manage categories"
on public.knowledge_categories
using (
  (auth.jwt() ->> 'aal') = 'aal2'
  and exists (
    select 1
    from public.admin_roles
    where admin_roles.user_id = auth.uid()
      and admin_roles.role = 'owner'
  )
)
with check (
  (auth.jwt() ->> 'aal') = 'aal2'
  and exists (
    select 1
    from public.admin_roles
    where admin_roles.user_id = auth.uid()
      and admin_roles.role = 'owner'
  )
);

commit;
