-- PROPOSAL FOR REVIEW. Not in supabase/migrations on purpose: nothing applies it automatically.
-- Hash format 1 does not cover actor_role, property_id, outlet_id (audit) or reason (versions), and the
-- verifiers accept a format 1 row anywhere. This seals the content of today's format 1 rows once, inside
-- the format 2 chain, and rejects any format 1 row added later. Existing rows are not rewritten.
-- It aborts, changing nothing, if the existing history does not already verify.
begin;
lock table public.audit_log, public.haccp_record_versions in share row exclusive mode;

create or replace function public.audit_v1_digest(p_max_id bigint) returns text
language sql stable security definer set search_path = '' set timezone = 'UTC' as $$
  select encode(sha256(convert_to(coalesce(string_agg(jsonb_build_array(a.id, a.at, a.actor, a.actor_role, a.action, a.table_name,
    a.row_id, a.property_id, a.outlet_id, a.old_data, a.new_data, a.prev_hash, a.hash, a.hash_version)::text, '|' order by a.id), ''), 'UTF8')), 'hex')
  from public.audit_log a where a.hash_version = 1 and a.id <= p_max_id
$$;
create or replace function public.versions_v1_digest(p_max_id bigint) returns text
language sql stable security definer set search_path = '' set timezone = 'UTC' as $$
  select encode(sha256(convert_to(coalesce(string_agg(jsonb_build_array(v.id, v.record_id, v.version, v.data, v.changed_by, v.changed_at,
    v.reason, v.prev_hash, v.hash, v.hash_version)::text, '|' order by v.id), ''), 'UTF8')), 'hex')
  from public.haccp_record_versions v where v.hash_version = 1 and v.id <= p_max_id
$$;
revoke all on function public.audit_v1_digest(bigint), public.versions_v1_digest(bigint) from public, anon, authenticated, service_role;

do $$
declare
  r record;
  v_prev text := 'GENESIS';
  v_expected text;
  v_at timestamptz := clock_timestamp();
  v_new jsonb;
  v_max bigint;
  v_ver_max bigint;
begin
  if exists (select 1 from public.audit_log where action = 'SEAL' and table_name = 'audit_log') then
    return;  -- already sealed (run again, or re-applied after a rollback)
  end if;

  -- 1. the audit chain must verify, and format 1 rows must all precede format 2 rows
  if exists (select 1 from public.audit_log a where a.hash_version = 1
             and a.id > (select min(b.id) from public.audit_log b where b.hash_version = 2)) then
    raise exception 'not sealed: a format 1 audit row follows a format 2 row; investigate first';
  end if;
  for r in select * from public.audit_log order by id loop
    if r.hash_version = 1 then
      v_expected := encode(sha256(convert_to(
        v_prev || '|' || coalesce(r.actor::text, '') || '|' || r.action || '|' ||
        r.table_name || '|' || coalesce(r.row_id, '') || '|' ||
        coalesce(r.new_data::text, '') || '|' || coalesce(r.old_data::text, '') || '|' ||
        extract(epoch from r.at)::text, 'UTF8')), 'hex');
    elsif r.hash_version = 2 then
      v_expected := encode(sha256(convert_to(
        v_prev || '|v2|' || coalesce(r.actor::text, '') || '|' ||
        coalesce(r.actor_role, '') || '|' || r.action || '|' || r.table_name || '|' ||
        coalesce(r.row_id, '') || '|' || coalesce(r.property_id::text, '') || '|' ||
        coalesce(r.outlet_id::text, '') || '|' || coalesce(r.new_data::text, '') || '|' || coalesce(r.old_data::text, '') || '|' ||
        extract(epoch from r.at)::text, 'UTF8')), 'hex');
    else
      raise exception 'not sealed: audit chain is broken at row %', r.id;
    end if;
    if r.prev_hash <> v_prev or r.hash <> v_expected then raise exception 'not sealed: audit chain is broken at row %', r.id; end if;
    v_prev := r.hash;
  end loop;

  -- 2. every record version chain must verify
  for r in
    select v.*, lag(v.hash, 1, 'GENESIS') over w as expected_prev, row_number() over w as expected_version
    from public.haccp_record_versions v window w as (partition by v.record_id order by v.version)
  loop
    v_expected := encode(sha256(convert_to(
      r.expected_prev || case when r.hash_version = 2 then '|v2|' else '|' end || r.record_id::text || '|' || r.version::text || '|' ||
      r.data::text || '|' || r.changed_by::text || '|' || case when r.hash_version = 2 then r.reason || '|' else '' end ||
      extract(epoch from r.changed_at)::text, 'UTF8')), 'hex');
    if r.version <> r.expected_version or r.prev_hash <> r.expected_prev or r.hash <> v_expected then
      raise exception 'not sealed: version chain of record % is broken at version %', r.record_id, r.version;
    end if;
  end loop;

  select coalesce(max(id), 0) into v_max from public.audit_log where hash_version = 1;
  select coalesce(max(id), 0) into v_ver_max from public.haccp_record_versions where hash_version = 1;
  v_new := jsonb_build_object('v1_max_id', v_max, 'digest', public.audit_v1_digest(v_max),
    'versions_v1_max_id', v_ver_max, 'versions_digest', public.versions_v1_digest(v_ver_max));
  select coalesce((select a.hash from public.audit_log a order by a.id desc limit 1), 'GENESIS') into v_prev;
  insert into public.audit_log (at, actor_role, action, table_name, new_data, prev_hash, hash, hash_version)
  values (v_at, 'system', 'SEAL', 'audit_log', v_new, v_prev,
    encode(sha256(convert_to(v_prev || '|v2||system|SEAL|audit_log||||' || v_new::text || '||' ||
      extract(epoch from v_at)::text, 'UTF8')), 'hex'), 2);
end $$;

create or replace function public.verify_audit_chain() returns bigint
language plpgsql stable security definer set search_path = '' as $$
declare
  r record;
  v_prev text := 'GENESIS';
  v_expected text;
  v_seal jsonb;
begin
  if not public.is_owner() then
    raise exception 'not allowed' using errcode = '42501';
  end if;
  select s.new_data into v_seal from public.audit_log s
  where s.action = 'SEAL' and s.table_name = 'audit_log' and s.hash_version = 2 order by s.id limit 1;
  if v_seal is null then return 0; end if;  -- 0 = the history seal is missing
  for r in select * from public.audit_log order by id loop
    -- no version 1 row may appear after the sealed history
    if r.hash_version = 1 and r.id > (v_seal ->> 'v1_max_id')::bigint then return r.id; end if;
    if r.hash_version = 1 then
      v_expected := encode(sha256(convert_to(
        v_prev || '|' || coalesce(r.actor::text, '') || '|' || r.action || '|' ||
        r.table_name || '|' || coalesce(r.row_id, '') || '|' ||
        coalesce(r.new_data::text, '') || '|' || coalesce(r.old_data::text, '') || '|' ||
        extract(epoch from r.at)::text, 'UTF8')), 'hex');
    elsif r.hash_version = 2 then
      v_expected := encode(sha256(convert_to(
        v_prev || '|v2|' || coalesce(r.actor::text, '') || '|' ||
        coalesce(r.actor_role, '') || '|' || r.action || '|' || r.table_name || '|' ||
        coalesce(r.row_id, '') || '|' || coalesce(r.property_id::text, '') || '|' ||
        coalesce(r.outlet_id::text, '') || '|' || coalesce(r.new_data::text, '') || '|' || coalesce(r.old_data::text, '') || '|' ||
        extract(epoch from r.at)::text, 'UTF8')), 'hex');
    else
      return r.id;
    end if;
    if r.prev_hash <> v_prev or r.hash <> v_expected then return r.id; end if;
    if r.action = 'SEAL' and r.table_name = 'audit_log'
       and public.audit_v1_digest((r.new_data ->> 'v1_max_id')::bigint) is distinct from r.new_data ->> 'digest' then
      return r.id;
    end if;
    if r.action = 'SEAL' and r.table_name = 'audit_log'
       and public.versions_v1_digest((r.new_data ->> 'versions_v1_max_id')::bigint) is distinct from r.new_data ->> 'versions_digest' then
      return r.id;
    end if;
    v_prev := r.hash;
  end loop;
  return null;
end $$;

create or replace function public.verify_record_version_chain(p_record uuid)
returns integer
language plpgsql stable security definer set search_path = '' as $$
declare
  r record;
  v_property uuid;
  v_outlet uuid;
  v_prev text := 'GENESIS';
  v_expected text;
  v_next integer := 1;
  v_v1_max bigint;
  v_digest_ok boolean;
begin
  select property_id, outlet_id into v_property, v_outlet
  from public.haccp_records where id = p_record;
  if not found then raise exception 'record not found' using errcode = 'P0002'; end if;
  if not public.is_owner() and not public.has_role_for_outlet(
    v_property, v_outlet, array['food_safety_manager']::public.app_role[]
  ) then
    raise exception 'not allowed' using errcode = '42501';
  end if;
  -- the sealed content is checked here too: managers can run this verifier but not the audit one
  select (s.new_data ->> 'versions_v1_max_id')::bigint,
         public.versions_v1_digest((s.new_data ->> 'versions_v1_max_id')::bigint) = s.new_data ->> 'versions_digest'
    into v_v1_max, v_digest_ok from public.audit_log s
  where s.action = 'SEAL' and s.table_name = 'audit_log' and s.hash_version = 2 order by s.id limit 1;
  for r in select id, version, data, changed_by, changed_at, reason, prev_hash, hash, hash_version
    from public.haccp_record_versions where record_id = p_record order by version
  loop
    if r.version <> v_next then return v_next; end if;
    if r.hash_version = 1 and (v_v1_max is null or r.id > v_v1_max or v_digest_ok is not true) then return r.version; end if;
    if r.hash_version = 1 then
      v_expected := encode(sha256(convert_to(
        v_prev || '|' || p_record::text || '|' || r.version::text || '|' ||
        r.data::text || '|' || r.changed_by::text || '|' ||
        extract(epoch from r.changed_at)::text, 'UTF8')), 'hex');
    elsif r.hash_version = 2 then
      v_expected := encode(sha256(convert_to(
        v_prev || '|v2|' || p_record::text || '|' || r.version::text || '|' ||
        r.data::text || '|' || r.changed_by::text || '|' || r.reason || '|' ||
        extract(epoch from r.changed_at)::text, 'UTF8')), 'hex');
    else
      return r.version;
    end if;
    if r.prev_hash <> v_prev or r.hash <> v_expected then return r.version; end if;
    v_prev := r.hash;
    v_next := v_next + 1;
  end loop;
  if v_next = 1 then return 1; end if;
  return null;
end $$;

revoke all on function public.verify_audit_chain(), public.verify_record_version_chain(uuid) from public, anon, authenticated, service_role;
grant execute on function public.verify_audit_chain(), public.verify_record_version_chain(uuid) to authenticated;

commit;
