-- TEST ONLY. Recreates the small part of Supabase that the migrations rely on, so the schema and
-- Row Level Security can be tested on a plain PostgreSQL 15+. Never run this on a real Supabase project.
do $$ begin
  if not exists (select 1 from pg_roles where rolname = 'anon') then create role anon nologin; end if;
  if not exists (select 1 from pg_roles where rolname = 'authenticated') then create role authenticated nologin; end if;
  if not exists (select 1 from pg_roles where rolname = 'service_role') then create role service_role nologin bypassrls; end if;
end $$;
create schema if not exists auth;
create table auth.users (id uuid primary key default gen_random_uuid(), email text, raw_user_meta_data jsonb default '{}'::jsonb);
create function auth.jwt() returns jsonb language sql stable as $$ select coalesce(nullif(current_setting('request.jwt.claims', true), ''), '{}')::jsonb $$;
create function auth.uid() returns uuid language sql stable as $$ select nullif(auth.jwt() ->> 'sub', '')::uuid $$;
create function auth.role() returns text language sql stable as $$ select coalesce(auth.jwt() ->> 'role', current_user) $$;
grant usage on schema auth to anon, authenticated;
grant execute on all functions in schema auth to anon, authenticated;


-- Minimal pre-existing site tables. admin_roles mirrors the inspected production schema
-- contract (PK/FK/CHECK/created_at/RLS/self-read/SELECT-only grant), without production rows.
-- Knowledge tables remain privilege-surface fixtures, not full production schema replicas.
create table public.admin_roles (
  user_id uuid primary key
    references auth.users(id) on delete cascade,
  role text not null
    check (role in ('owner', 'admin')),
  created_at timestamptz not null
);
create table public.knowledge_articles (
  id uuid primary key default gen_random_uuid(),
  status text not null default 'draft'
);
create table public.knowledge_categories (
  id uuid primary key default gen_random_uuid(),
  is_published boolean not null default false
);
alter table public.admin_roles enable row level security;
-- Production contract: RLS enabled but not forced; authenticated reads only their own role.
alter table public.knowledge_articles enable row level security;
alter table public.knowledge_categories enable row level security;

create policy "Users can read their own role" on public.admin_roles
  for select to authenticated using (auth.uid() = user_id);
create policy "Public read published articles" on public.knowledge_articles
  for select to anon, authenticated using (status = 'published');
create policy "Owners manage articles" on public.knowledge_articles
  for all to authenticated using (
    exists (select 1 from public.admin_roles a where a.user_id = auth.uid() and a.role = 'owner')
  ) with check (
    exists (select 1 from public.admin_roles a where a.user_id = auth.uid() and a.role = 'owner')
  );
create policy "Public read published categories" on public.knowledge_categories
  for select to anon, authenticated using (is_published = true);
create policy "Owners manage categories" on public.knowledge_categories
  for all to authenticated using (
    exists (select 1 from public.admin_roles a where a.user_id = auth.uid() and a.role = 'owner')
  ) with check (
    exists (select 1 from public.admin_roles a where a.user_id = auth.uid() and a.role = 'owner')
  );

grant select on public.admin_roles to authenticated;
grant select on public.knowledge_articles, public.knowledge_categories to anon, authenticated;
grant insert, update, delete on public.knowledge_articles, public.knowledge_categories to authenticated;
