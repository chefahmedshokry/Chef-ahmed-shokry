-- Test-only regression coverage for AAL2 protection on the existing knowledge tables.
-- Run only through tools/test_supabase.sh against its disposable PostgreSQL database.
\set ON_ERROR_STOP on

insert into public.admin_roles (user_id, role)
values ('00000000-0000-0000-0000-0000000000a0', 'owner')
on conflict (user_id) do update set role = excluded.role;

-- Seed one published row using the privileged test connection.
insert into public.knowledge_articles (status) values ('published');
insert into public.knowledge_categories (is_published) values (true);

-- AAL1 owner cannot INSERT.
begin;
set local role authenticated;
select set_config('request.jwt.claims',
  '{"sub":"00000000-0000-0000-0000-0000000000a0","role":"authenticated","aal":"aal1"}', true);
do $$
begin
  begin
    insert into public.knowledge_articles default values;
    raise exception 'FAIL: AAL1 owner unexpectedly inserted an article';
  exception when insufficient_privilege then
    raise notice 'PASS: AAL1 owner article INSERT denied';
  end;
  begin
    insert into public.knowledge_categories default values;
    raise exception 'FAIL: AAL1 owner unexpectedly inserted a category';
  exception when insufficient_privilege then
    raise notice 'PASS: AAL1 owner category INSERT denied';
  end;
end $$;
rollback;

-- AAL2 owner can INSERT, UPDATE and DELETE both resource types.
begin;
set local role authenticated;
select set_config('request.jwt.claims',
  '{"sub":"00000000-0000-0000-0000-0000000000a0","role":"authenticated","aal":"aal2"}', true);
insert into public.knowledge_articles default values;
insert into public.knowledge_categories default values;
update public.knowledge_articles set status = 'draft' where status <> 'draft';
update public.knowledge_categories set is_published = false where is_published;
delete from public.knowledge_articles where status = 'draft';
delete from public.knowledge_categories where not is_published;
do $$ begin raise notice 'PASS: AAL2 owner article/category writes allowed'; end $$;
rollback;

-- AAL2 non-owner cannot write.
begin;
set local role authenticated;
select set_config('request.jwt.claims',
  '{"sub":"00000000-0000-0000-0000-0000000000a1","role":"authenticated","aal":"aal2"}', true);
do $$
begin
  begin
    insert into public.knowledge_articles default values;
    raise exception 'FAIL: non-owner unexpectedly inserted an article';
  exception when insufficient_privilege then
    raise notice 'PASS: non-owner article INSERT denied';
  end;
end $$;
rollback;

-- Anonymous users retain published-only SELECT access.
begin;
set local role anon;
select set_config('request.jwt.claims', '{"role":"anon"}', true);
do $$
declare n bigint;
begin
  select count(*) into n from public.knowledge_articles where status = 'published';
  if n <> 1 then raise exception 'FAIL: anon published article read'; end if;
  select count(*) into n from public.knowledge_articles where status <> 'published';
  if n <> 0 then raise exception 'FAIL: anon saw unpublished article'; end if;
  select count(*) into n from public.knowledge_categories where is_published;
  if n <> 1 then raise exception 'FAIL: anon published category read'; end if;
  select count(*) into n from public.knowledge_categories where not is_published;
  if n <> 0 then raise exception 'FAIL: anon saw unpublished category'; end if;
  raise notice 'PASS: anon retains published-only article/category reads';
end $$;
rollback;
