-- Audit-chain serialisation (C1, H15), history seal (M1, M6, M7), integrity verification (H13, H14).
-- Local validation only; never run against a remote project without explicit approval.
begin;
set local lock_timeout = '10s';
lock table public.haccp_records, public.haccp_record_versions, public.audit_log in share row exclusive mode;

create schema if not exists private;

-- One row holds the chain tip. Every writer updates this same row, so READ COMMITTED writers queue and
-- REPEATABLE READ / SERIALIZABLE writers with a stale snapshot fail with 40001 instead of forking.
create table private.audit_chain_head (
  one boolean primary key default true check (one),
  last_id bigint not null,
  last_hash text not null,
  row_count bigint not null
);
revoke all on private.audit_chain_head from public, anon, authenticated, service_role;
insert into private.audit_chain_head (last_id, last_hash, row_count)
select coalesce((select id from public.audit_log order by id desc limit 1), 0),
       coalesce((select hash from public.audit_log order by id desc limit 1), 'GENESIS'),
       (select count(*) from public.audit_log);

create or replace function public.audit_row() returns trigger
language plpgsql security definer set search_path = '' as $$
declare
  j_new jsonb := case when tg_op = 'DELETE' then null else to_jsonb(new) end;
  j_old jsonb := case when tg_op = 'INSERT' then null else to_jsonb(old) end;
  j jsonb := coalesce(j_new, j_old);
  v_prop uuid; v_outlet uuid; v_prev text; v_at timestamptz; v_actor uuid := auth.uid();
  v_actor_role text;
  v_row text := case when tg_table_name = 'admin_roles' then j ->> 'user_id' else coalesce(j ->> 'id', j ->> 'key', j ->> 'code', j ->> 'user_id') end;
  v_hash text; v_id bigint;
begin
  v_prop := nullif(j ->> 'property_id', '')::uuid;
  v_outlet := nullif(j ->> 'outlet_id', '')::uuid;
  if v_prop is null and tg_table_name = 'properties' then v_prop := nullif(j ->> 'id', '')::uuid; end if;
  if v_outlet is null and tg_table_name = 'outlets' then v_outlet := nullif(j ->> 'id', '')::uuid; end if;
  if tg_table_name in ('haccp_record_versions', 'record_reviews', 'corrective_actions')
     and (v_prop is null or v_outlet is null) then
    select coalesce(v_prop, r.property_id), coalesce(v_outlet, r.outlet_id) into v_prop, v_outlet
    from public.haccp_records r where r.id = (j ->> 'record_id')::uuid;
  end if;
  if public.is_owner() then
    v_actor_role := 'owner';
  elsif v_actor is not null then
    select m.role::text into v_actor_role
    from public.memberships m join public.profiles p on p.id = m.user_id
    where m.user_id = v_actor and m.property_id = v_prop
      and (m.outlet_id is null or (v_outlet is not null and m.outlet_id = v_outlet))
      and m.active and p.active and (m.role in ('employee', 'supervisor') or public.aal2())
    order by case m.role when 'admin' then 1 when 'food_safety_manager' then 2 when 'supervisor' then 3 else 4 end
    limit 1;
  end if;
  v_actor_role := coalesce(v_actor_role, case when v_actor is null then 'system' else 'authenticated_user' end);

  select h.last_hash into strict v_prev from private.audit_chain_head h where h.one for update;
  v_at := clock_timestamp();
  v_hash := encode(sha256(convert_to(
    v_prev || '|v2|' || coalesce(v_actor::text, '') || '|' || v_actor_role || '|' ||
    tg_op || '|' || tg_table_name || '|' || coalesce(v_row, '') || '|' ||
    coalesce(v_prop::text, '') || '|' || coalesce(v_outlet::text, '') || '|' || coalesce(j_new::text, '') || '|' ||
    coalesce(j_old::text, '') || '|' || extract(epoch from v_at)::text, 'UTF8')), 'hex');
  insert into public.audit_log
    (at, actor, actor_role, action, table_name, row_id, property_id, outlet_id, old_data, new_data, prev_hash, hash, hash_version)
  values (v_at, v_actor, v_actor_role, tg_op, tg_table_name, v_row, v_prop, v_outlet, j_old, j_new, v_prev, v_hash, 2)
  returning id into v_id;
  update private.audit_chain_head set last_id = v_id, last_hash = v_hash, row_count = row_count + 1 where one;
  return null;
end $$;
revoke all on function public.audit_row() from public, anon, authenticated, service_role;

-- The integrity comparison identifies an owner-registry row by user_id, so there must be exactly one per user.
do $$
begin
  if not exists (select 1 from pg_index i join pg_attribute a on a.attrelid = i.indrelid and a.attnum = i.indkey[0]
                 where i.indrelid = 'public.admin_roles'::regclass and i.indisunique and i.indnkeyatts = 1
                   and i.indpred is null and a.attname = 'user_id') then
    raise exception 'HACCP migration blocked: public.admin_roles needs a unique index on user_id alone';
  end if;
end $$;
-- L8: changes to the owner registry are audited.
create trigger admin_roles_audit after insert or update or delete on public.admin_roles
  for each row execute function public.audit_row();
-- baseline entry for owners that existed before this table was audited
update public.admin_roles set user_id = user_id;

-- ---------------------------------------------------------------- history seal for format 1 rows
create or replace function private.audit_v1_digest(p_max_id bigint) returns text
language sql stable set search_path = '' set timezone = 'UTC' as $$
  select encode(sha256(convert_to(coalesce(string_agg(jsonb_build_array(a.id, a.at, a.actor, a.actor_role, a.action, a.table_name,
    a.row_id, a.property_id, a.outlet_id, a.old_data, a.new_data, a.prev_hash, a.hash, a.hash_version)::text, '|' order by a.id), ''), 'UTF8')), 'hex')
  from public.audit_log a where a.hash_version = 1 and a.id <= p_max_id
$$;
create or replace function private.versions_v1_digest(p_max_id bigint) returns text
language sql stable set search_path = '' set timezone = 'UTC' as $$
  select encode(sha256(convert_to(coalesce(string_agg(jsonb_build_array(v.id, v.record_id, v.version, v.data, v.changed_by, v.changed_at,
    v.reason, v.prev_hash, v.hash, v.hash_version)::text, '|' order by v.id), ''), 'UTF8')), 'hex')
  from public.haccp_record_versions v where v.hash_version = 1 and v.id <= p_max_id
$$;
create table private.history_seal (
  one boolean primary key default true check (one),
  audit_max_id bigint not null, audit_digest text not null,
  version_max_id bigint not null, version_digest text not null,
  sealed_at timestamptz not null default now()
);
revoke all on private.history_seal from public, anon, authenticated, service_role;

create or replace function private.limit_rows() returns setof jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if to_regclass('public.critical_limits') is null then return; end if;
  return query execute 'select to_jsonb(x) from public.critical_limits x';
end $$;
revoke all on function private.limit_rows() from public, anon, authenticated, service_role;

-- Returns every problem found. Empty result = intact. Internal: no permission check here.
create or replace function private.integrity_problems() returns table (problem text, ref text)
language plpgsql stable security definer set search_path = '' as $$
declare
  r record; v_prev text := 'GENESIS'; v_expected text; v_n bigint := 0; v_last bigint := 0;
  s private.history_seal; h private.audit_chain_head;
begin
  select * into s from private.history_seal;
  if not found then problem := 'history_seal_missing'; ref := ''; return next; end if;
  for r in select * from public.audit_log order by id loop
    if r.hash_version = 1 and r.id > coalesce(s.audit_max_id, 0) then
      problem := 'audit_format1_after_seal'; ref := r.id::text; return next;
    end if;
    if r.hash_version = 1 then
      v_expected := encode(sha256(convert_to(v_prev || '|' || coalesce(r.actor::text, '') || '|' || r.action || '|' ||
        r.table_name || '|' || coalesce(r.row_id, '') || '|' || coalesce(r.new_data::text, '') || '|' ||
        coalesce(r.old_data::text, '') || '|' || extract(epoch from r.at)::text, 'UTF8')), 'hex');
    else
      v_expected := encode(sha256(convert_to(v_prev || '|v2|' || coalesce(r.actor::text, '') || '|' ||
        coalesce(r.actor_role, '') || '|' || r.action || '|' || r.table_name || '|' || coalesce(r.row_id, '') || '|' ||
        coalesce(r.property_id::text, '') || '|' || coalesce(r.outlet_id::text, '') || '|' ||
        coalesce(r.new_data::text, '') || '|' || coalesce(r.old_data::text, '') || '|' || extract(epoch from r.at)::text, 'UTF8')), 'hex');
    end if;
    if r.prev_hash <> v_prev or r.hash <> v_expected then problem := 'audit_chain_broken'; ref := r.id::text; return next; end if;
    v_prev := r.hash; v_n := v_n + 1; v_last := r.id;
  end loop;
  select * into h from private.audit_chain_head;
  if h.last_hash is distinct from v_prev or h.row_count <> v_n or h.last_id <> v_last then
    problem := 'audit_tail_mismatch'; ref := coalesce(h.last_id, 0)::text; return next;
  end if;
  if s.one is not null then
    if private.audit_v1_digest(s.audit_max_id) <> s.audit_digest then problem := 'audit_sealed_history_changed'; ref := ''; return next; end if;
    if private.versions_v1_digest(s.version_max_id) <> s.version_digest then problem := 'version_sealed_history_changed'; ref := ''; return next; end if;
  end if;

  return query
  with v as (
    select x.*, lag(x.hash, 1, 'GENESIS') over w as expected_prev, row_number() over w as expected_version
    from public.haccp_record_versions x window w as (partition by x.record_id order by x.version)
  )
  select 'version_chain_broken'::text, v.record_id::text || ' v' || v.version from v
  where v.version <> v.expected_version or v.prev_hash <> v.expected_prev
     or (v.hash_version = 1 and v.id > coalesce(s.version_max_id, 0))
     or v.hash <> encode(sha256(convert_to(v.expected_prev || case when v.hash_version = 2 then '|v2|' else '|' end ||
          v.record_id::text || '|' || v.version::text || '|' || v.data::text || '|' || v.changed_by::text || '|' ||
          case when v.hash_version = 2 then v.reason || '|' else '' end || extract(epoch from v.changed_at)::text, 'UTF8')), 'hex');

  -- the live record must be its latest version
  return query
  select 'record_differs_from_latest_version'::text, rec.id::text
  from public.haccp_records rec
  left join lateral (select x.version, x.data from public.haccp_record_versions x
                     where x.record_id = rec.id order by x.version desc limit 1) lv on true
  where lv.version is distinct from rec.current_version or lv.data is distinct from rec.data;

  -- versions and audit entries must match one to one
  return query
  select 'version_without_audit_entry'::text, x.record_id::text || ' v' || x.version
  from public.haccp_record_versions x
  where not exists (select 1 from public.audit_log a where a.table_name = 'haccp_record_versions' and a.action = 'INSERT'
                    and a.row_id = x.id::text and a.new_data ->> 'hash' = x.hash);
  return query
  select 'audited_version_missing'::text, coalesce(a.new_data ->> 'record_id', '') || ' v' || coalesce(a.new_data ->> 'version', '')
  from public.audit_log a
  where a.table_name = 'haccp_record_versions' and a.action = 'INSERT'
    and not exists (select 1 from public.haccp_record_versions x where x.id::text = a.row_id and x.hash = a.new_data ->> 'hash');

  -- every audited row of the history tables must still exist, and the live row must equal its last audit entry
  return query
  with last as (
    select distinct on (a.table_name, a.row_id) a.table_name, a.row_id, a.action, a.new_data
    from public.audit_log a
    where a.table_name in ('haccp_records', 'record_reviews', 'corrective_actions', 'memberships', 'profiles',
                           'properties', 'outlets', 'admin_roles', 'critical_limits')
    order by a.table_name, a.row_id, a.id desc
  ), live as (
    select 'haccp_records'::text as t, x.id::text as i, to_jsonb(x) as j from public.haccp_records x
    union all select 'record_reviews', x.id::text, to_jsonb(x) from public.record_reviews x
    union all select 'corrective_actions', x.id::text, to_jsonb(x) from public.corrective_actions x
    union all select 'memberships', x.id::text, to_jsonb(x) from public.memberships x
    union all select 'profiles', x.id::text, to_jsonb(x) from public.profiles x
    union all select 'properties', x.id::text, to_jsonb(x) from public.properties x
    union all select 'outlets', x.id::text, to_jsonb(x) from public.outlets x
    union all select 'admin_roles', x.user_id::text, to_jsonb(x) from public.admin_roles x
    -- the table is created by the next migration
    union all select 'critical_limits', x ->> 'id', x from private.limit_rows() x
  )
  select case when live.i is null then 'audited_row_missing' when last.row_id is null then 'row_without_audit_entry'
              else 'row_differs_from_audit' end::text,
         coalesce(live.t, last.table_name) || ' ' || coalesce(live.i, last.row_id)
  from last full join live on live.t = last.table_name and live.i = last.row_id
  where (live.i is null and last.action <> 'DELETE') or last.row_id is null or (live.i is not null and last.action = 'DELETE')
     -- timestamps are compared as instants, because their text depends on the writer's time zone
     or exists (
       select 1 from jsonb_each_text(last.new_data) e
       where (last.table_name <> 'admin_roles' or e.key in ('user_id', 'role')) and case when e.key in ('created_at', 'updated_at', 'closed_at', 'due_at', 'reviewed_at')
                  then e.value::timestamptz is distinct from (live.j ->> e.key)::timestamptz
                  else e.value is distinct from (live.j ->> e.key) end);
end $$;
revoke all on function private.integrity_problems(), private.audit_v1_digest(bigint), private.versions_v1_digest(bigint)
  from public, anon, authenticated, service_role;

-- Refuse to seal a history that does not already verify.
insert into private.history_seal (audit_max_id, audit_digest, version_max_id, version_digest)
select a.m, private.audit_v1_digest(a.m), v.m, private.versions_v1_digest(v.m)
from (select coalesce(max(id), 0) m from public.audit_log where hash_version = 1) a,
     (select coalesce(max(id), 0) m from public.haccp_record_versions where hash_version = 1) v;
do $$
declare v_bad text;
begin
  select string_agg(problem || ' ' || ref, '; ') into v_bad from (select * from private.integrity_problems() limit 5) q;
  if v_bad is not null then raise exception 'history not sealed, investigate first: %', v_bad; end if;
end $$;

-- Owner (with MFA), or a direct database login that may act as the function owner (operator, restore test).
create or replace function private.may_verify() returns boolean
language sql stable security definer set search_path = '' as $$
  select public.is_owner() or (auth.uid() is null
    and coalesce(current_setting('role', true), 'none') in ('none', '')
    and pg_has_role(session_user, current_user, 'member'))
$$;
revoke all on function private.may_verify() from public, anon, authenticated, service_role;

create or replace function public.verify_integrity() returns table (problem text, ref text)
language plpgsql stable security definer set search_path = '' as $$
begin
  if not private.may_verify() then raise exception 'not allowed' using errcode = '42501'; end if;
  return query select * from private.integrity_problems();
end $$;

create or replace function public.verify_audit_chain() returns bigint
language plpgsql stable security definer set search_path = '' as $$
declare v bigint;
begin
  if not private.may_verify() then raise exception 'not allowed' using errcode = '42501'; end if;
  select case when p.ref ~ '^[0-9]+$' then p.ref::bigint else 0 end into v
  from private.integrity_problems() p where p.problem like 'audit%' or p.problem = 'history_seal_missing' limit 1;
  return v;
end $$;

-- A checkpoint stored OUTSIDE this database detects a rewrite of the whole history (tools/haccp_backup.sh writes one).
create or replace function public.export_checkpoint() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not private.may_verify() then raise exception 'not allowed' using errcode = '42501'; end if;
  return (select jsonb_build_object('format', 1, 'taken_at', to_char(now() at time zone 'UTC', 'YYYY-MM-DD"T"HH24:MI:SS"Z"'),
    'audit_last_id', h.last_id, 'audit_last_hash', h.last_hash, 'audit_rows', h.row_count,
    'records', (select count(*) from public.haccp_records), 'versions', (select count(*) from public.haccp_record_versions),
    'reviews', (select count(*) from public.record_reviews), 'corrective_actions', (select count(*) from public.corrective_actions))
    from private.audit_chain_head h);
end $$;

create or replace function public.verify_checkpoint(p jsonb) returns table (problem text, ref text)
language plpgsql stable security definer set search_path = '' as $$
begin
  if not private.may_verify() then raise exception 'not allowed' using errcode = '42501'; end if;
  return query select * from private.integrity_problems();
  if not exists (select 1 from public.audit_log a where a.id = (p ->> 'audit_last_id')::bigint and a.hash = p ->> 'audit_last_hash') then
    problem := 'checkpoint_entry_missing_or_rewritten'; ref := p ->> 'audit_last_id'; return next;
  end if;
  if (select count(*) from public.audit_log a where a.id <= (p ->> 'audit_last_id')::bigint) <> (p ->> 'audit_rows')::bigint then
    problem := 'checkpoint_row_count_differs'; ref := p ->> 'audit_rows'; return next;
  end if;
end $$;

revoke all on function public.verify_integrity(), public.verify_audit_chain(), public.export_checkpoint(), public.verify_checkpoint(jsonb)
  from public, anon, authenticated, service_role;
grant execute on function public.verify_integrity(), public.verify_audit_chain(), public.export_checkpoint(), public.verify_checkpoint(jsonb)
  to authenticated;
commit;
