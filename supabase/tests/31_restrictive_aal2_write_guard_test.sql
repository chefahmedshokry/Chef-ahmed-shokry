-- Regression tests for restrictive AAL2 write guards.
-- Disposable PostgreSQL only; run through tools/test_supabase.sh.
\set ON_ERROR_STOP on

-- Simulate a future/stray permissive policy. PostgreSQL ORs permissive policies;
-- the restrictive guards must still prevent this policy from granting writes.
create policy "TEST stray permissive write policy"
on public.knowledge_articles
as permissive
for all
to authenticated
using (true)
with check (true);

create policy "TEST stray permissive write policy"
on public.knowledge_categories
as permissive
for all
to authenticated
using (true)
with check (true);

-- Seed rows using the privileged test connection.
insert into public.knowledge_articles(status) values ('draft'), ('published');
insert into public.knowledge_categories(is_published) values (false), (true);

-- AAL1 owner remains blocked even with the deliberately permissive stray policies.
begin;
set local role authenticated;
select set_config('request.jwt.claims',
  '{"sub":"00000000-0000-0000-0000-0000000000a0","role":"authenticated","aal":"aal1"}', true);
do $$
begin
  begin
    insert into public.knowledge_articles default values;
    raise exception 'FAIL: stray permissive policy bypassed article AAL2 guard';
  exception when insufficient_privilege then
    raise notice 'PASS: stray permissive policy cannot bypass article AAL2 guard';
  end;
  begin
    insert into public.knowledge_categories default values;
    raise exception 'FAIL: stray permissive policy bypassed category AAL2 guard';
  exception when insufficient_privilege then
    raise notice 'PASS: stray permissive policy cannot bypass category AAL2 guard';
  end;
end $$;
rollback;

-- AAL2 non-owner remains blocked by the restrictive owner requirement.
begin;
set local role authenticated;
select set_config('request.jwt.claims',
  '{"sub":"00000000-0000-0000-0000-0000000000a1","role":"authenticated","aal":"aal2"}', true);
do $$
begin
  begin
    insert into public.knowledge_articles default values;
    raise exception 'FAIL: non-owner inserted article';
  exception when insufficient_privilege then
    raise notice 'PASS: AAL2 non-owner article INSERT denied';
  end;
  begin
    insert into public.knowledge_categories default values;
    raise exception 'FAIL: non-owner inserted category';
  exception when insufficient_privilege then
    raise notice 'PASS: AAL2 non-owner category INSERT denied';
  end;
end $$;
rollback;

-- AAL1 owner UPDATE/DELETE cannot affect rows.
begin;
set local role authenticated;
select set_config('request.jwt.claims',
  '{"sub":"00000000-0000-0000-0000-0000000000a0","role":"authenticated","aal":"aal1"}', true);
do $$
declare n bigint;
begin
  update public.knowledge_articles set status = 'changed' where status = 'draft';
  get diagnostics n = row_count;
  if n <> 0 then raise exception 'FAIL: AAL1 owner updated articles'; end if;
  update public.knowledge_categories set is_published = true where not is_published;
  get diagnostics n = row_count;
  if n <> 0 then raise exception 'FAIL: AAL1 owner updated categories'; end if;
  delete from public.knowledge_articles where status = 'draft';
  get diagnostics n = row_count;
  if n <> 0 then raise exception 'FAIL: AAL1 owner deleted articles'; end if;
  delete from public.knowledge_categories where not is_published;
  get diagnostics n = row_count;
  if n <> 0 then raise exception 'FAIL: AAL1 owner deleted categories'; end if;
  raise notice 'PASS: AAL1 owner UPDATE/DELETE affect zero rows';
end $$;
rollback;

-- AAL2 owner can still mutate both tables.
begin;
set local role authenticated;
select set_config('request.jwt.claims',
  '{"sub":"00000000-0000-0000-0000-0000000000a0","role":"authenticated","aal":"aal2"}', true);
insert into public.knowledge_articles default values;
insert into public.knowledge_categories default values;
update public.knowledge_articles set status = 'reviewed' where status = 'draft';
update public.knowledge_categories set is_published = true where not is_published;
insert into public.knowledge_categories(is_published) values (false);
delete from public.knowledge_articles where status = 'reviewed';
delete from public.knowledge_categories where is_published = false;
do $$ begin raise notice 'PASS: AAL2 owner INSERT/UPDATE/DELETE allowed'; end $$;
rollback;

-- Anonymous published-only SELECT behaviour is unchanged.
begin;
set local role anon;
select set_config('request.jwt.claims', '{"role":"anon"}', true);
do $$
declare n bigint;
begin
  select count(*) into n from public.knowledge_articles where status = 'published';
  if n <> 2 then raise exception 'FAIL: anon published article count changed'; end if;
  select count(*) into n from public.knowledge_articles where status = 'draft';
  if n <> 0 then raise exception 'FAIL: anon draft article should be hidden'; end if;
  select count(*) into n from public.knowledge_categories where is_published;
  if n <> 2 then raise exception 'FAIL: anon published category count changed'; end if;
  select count(*) into n from public.knowledge_categories where not is_published;
  if n <> 0 then raise exception 'FAIL: anon unpublished category should be hidden'; end if;
  raise notice 'PASS: anon published-only reads preserved';
end $$;
rollback;
