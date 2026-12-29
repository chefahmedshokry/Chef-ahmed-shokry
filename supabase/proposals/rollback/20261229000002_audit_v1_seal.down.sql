-- Restores the verifiers of 20261225000001. The SEAL row stays: the audit log is append only.
begin;
create or replace function public.verify_audit_chain() returns bigint
language plpgsql stable security definer set search_path = '' as $$
declare
  r record;
  v_prev text := 'GENESIS';
  v_expected text;
begin
  if not public.is_owner() then
    raise exception 'not allowed' using errcode = '42501';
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
      return r.id;
    end if;
    if r.prev_hash <> v_prev or r.hash <> v_expected then return r.id; end if;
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
begin
  select property_id, outlet_id into v_property, v_outlet
  from public.haccp_records where id = p_record;
  if not found then raise exception 'record not found' using errcode = 'P0002'; end if;
  if not public.is_owner() and not public.has_role_for_outlet(
    v_property, v_outlet, array['food_safety_manager']::public.app_role[]
  ) then
    raise exception 'not allowed' using errcode = '42501';
  end if;
  for r in select version, data, changed_by, changed_at, reason, prev_hash, hash, hash_version
    from public.haccp_record_versions where record_id = p_record order by version
  loop
    if r.version <> v_next then return v_next; end if;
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

drop function public.audit_v1_digest(bigint), public.versions_v1_digest(bigint);
commit;
