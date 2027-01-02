-- DISPOSABLE PROJECTS ONLY. Stand-ins for the site tables that exist in production and no migration creates.
begin;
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
commit;
