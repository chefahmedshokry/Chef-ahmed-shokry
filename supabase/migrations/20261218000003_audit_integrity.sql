-- Audit trail, hash chains, immutability and input guards.

-- ---------------------------------------------------------------- append-only protection
create or replace function public.forbid_change() returns trigger
language plpgsql set search_path = '' as $$
begin
  raise exception '% is append-only: % is not allowed', tg_table_name, tg_op using errcode = '42501';
end $$;

create trigger audit_log_no_update before update or delete on public.audit_log
  for each row execute function public.forbid_change();
create trigger audit_log_no_truncate before truncate on public.audit_log
  for each statement execute function public.forbid_change();
create trigger versions_no_update before update or delete on public.haccp_record_versions
  for each row execute function public.forbid_change();
create trigger versions_no_truncate before truncate on public.haccp_record_versions
  for each statement execute function public.forbid_change();
create trigger reviews_no_update before update or delete on public.record_reviews
  for each row execute function public.forbid_change();
create trigger reviews_no_truncate before truncate on public.record_reviews
  for each statement execute function public.forbid_change();

-- Records and corrective actions may change only inside the workflow functions (which set app.workflow).
create or replace function public.require_workflow() returns trigger
language plpgsql set search_path = '' as $$
begin
  if tg_op = 'DELETE' then
    raise exception '% rows cannot be deleted', tg_table_name using errcode = '42501';
  end if;
  if coalesce(current_setting('app.workflow', true), '') <> 'on' then
    raise exception '% rows change only through the audited workflow functions', tg_table_name using errcode = '42501';
  end if;
  return new;
end $$;

create trigger records_workflow_only before update or delete on public.haccp_records
  for each row execute function public.require_workflow();
create trigger ca_workflow_only before update or delete on public.corrective_actions
  for each row execute function public.require_workflow();
create trigger records_no_truncate before truncate on public.haccp_records
  for each statement execute function public.forbid_change();

-- ---------------------------------------------------------------- audit log with hash chain
create or replace function public.audit_row() returns trigger
language plpgsql security definer set search_path = '' as $$
declare
  j_new jsonb := case when tg_op = 'DELETE' then null else to_jsonb(new) end;
  j_old jsonb := case when tg_op = 'INSERT' then null else to_jsonb(old) end;
  j jsonb := coalesce(j_new, j_old);
  v_prop uuid;
  v_prev text;
  v_at timestamptz := clock_timestamp();
  v_actor uuid := auth.uid();
  v_row text := coalesce(j ->> 'id', j ->> 'key', j ->> 'code', j ->> 'user_id');
  v_hash text;
begin
  v_prop := nullif(j ->> 'property_id', '')::uuid;
  if v_prop is null and tg_table_name in ('haccp_record_versions', 'record_reviews') then
    select r.property_id into v_prop from public.haccp_records r where r.id = (j ->> 'record_id')::uuid;
  end if;
  perform pg_advisory_xact_lock(7771001);
  select a.hash into v_prev from public.audit_log a order by a.id desc limit 1;
  v_prev := coalesce(v_prev, 'GENESIS');
  v_hash := encode(sha256(convert_to(
    v_prev || '|' || coalesce(v_actor::text, '') || '|' || tg_op || '|' || tg_table_name || '|' ||
    coalesce(v_row, '') || '|' || coalesce(j_new::text, '') || '|' || coalesce(j_old::text, '') || '|' || extract(epoch from v_at)::text,
    'UTF8')), 'hex');
  insert into public.audit_log (at, actor, actor_role, action, table_name, row_id, property_id, old_data, new_data, prev_hash, hash)
  values (v_at, v_actor, (select auth.role()), tg_op, tg_table_name, v_row, v_prop, j_old, j_new, v_prev, v_hash);
  return null;
end $$;

do $$
declare t text;
begin
  foreach t in array array['properties', 'outlets', 'profiles', 'memberships', 'owners', 'record_types',
    'haccp_records', 'haccp_record_versions', 'record_reviews', 'corrective_actions', 'site_settings', 'content_drafts']
  loop
    execute format('create trigger %I after insert or update or delete on public.%I for each row execute function public.audit_row()',
                   t || '_audit', t);
  end loop;
end $$;

-- Recompute the chain. Returns the id of the first broken audit row, or null when intact.
create or replace function public.verify_audit_chain() returns bigint
language plpgsql stable security definer set search_path = '' as $$
declare
  r record;
  v_prev text := 'GENESIS';
  v_expected text;
begin
  if not (public.is_owner() or exists (
      select 1 from public.memberships m
      where m.user_id = auth.uid() and m.active and m.role in ('food_safety_manager', 'admin') and public.aal2())) then
    raise exception 'not allowed' using errcode = '42501';
  end if;
  for r in select * from public.audit_log order by id loop
    v_expected := encode(sha256(convert_to(
      v_prev || '|' || coalesce(r.actor::text, '') || '|' || r.action || '|' || r.table_name || '|' ||
      coalesce(r.row_id, '') || '|' || coalesce(r.new_data::text, '') || '|' || coalesce(r.old_data::text, '') || '|' || extract(epoch from r.at)::text,
      'UTF8')), 'hex');
    if r.prev_hash <> v_prev or r.hash <> v_expected then
      return r.id;
    end if;
    v_prev := r.hash;
  end loop;
  return null;
end $$;
grant execute on function public.verify_audit_chain() to authenticated;

-- ---------------------------------------------------------------- new users
-- Public sign-up must be disabled in the Supabase dashboard (see supabase/README.md). Even if an account
-- is created, its profile is inactive and it has no membership, so it can see and do nothing.
create or replace function public.handle_new_user() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  insert into public.profiles (id, full_name, active)
  values (new.id, left(coalesce(new.raw_user_meta_data ->> 'full_name', ''), 160), false)
  on conflict (id) do nothing;
  return new;
end $$;

create trigger on_auth_user_created after insert on auth.users
  for each row execute function public.handle_new_user();

-- A user may edit their own name/language, but only the owner or an administrator of a shared property
-- may activate or deactivate an account.
create or replace function public.profiles_guard() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if new.id <> old.id then
    raise exception 'profile id is immutable' using errcode = '42501';
  end if;
  if new.active is distinct from old.active and not (
       public.is_owner() or exists (
         select 1 from public.memberships m
         where m.user_id = old.id and public.has_role(m.property_id, array['admin']::public.app_role[]))) then
    raise exception 'only the owner or a property administrator can change account activation' using errcode = '42501';
  end if;
  if new.id = auth.uid() and new.active is distinct from old.active and not public.is_owner() then
    raise exception 'administrators cannot activate their own account' using errcode = '42501';
  end if;
  return new;
end $$;
create trigger profiles_guard_trg before update on public.profiles
  for each row execute function public.profiles_guard();

-- ---------------------------------------------------------------- record input guards
-- The sequence is not exposed to API roles; numbers are issued only by this definer function.
create or replace function public.next_record_no() returns text
language sql security definer set search_path = '' as $$
  select 'HACCP-' || to_char(now() at time zone 'UTC', 'YYYYMMDD') || '-' || lpad(nextval('public.record_no_seq')::text, 6, '0')
$$;
revoke all on function public.next_record_no() from public, anon, authenticated;

create or replace function public.check_record_data(p_data jsonb, p_date date) returns void
language plpgsql immutable set search_path = '' as $$
declare
  allowed text[] := array['type','date','time','outlet','station','shift','service','area','item','supplier','lot','origin',
    'equipment','ccp','method','sample','reading','unit','limit','result','disposition','by','verified','supervisor',
    'parameter','checkTime','start','end','instrument','calDue','qty','hold','authority','actionOwner','actionDue',
    'effectiveness','chemical','concentration','contact','recipe','allergen','ticket','delivery','expiry','prepared',
    'discard','transport','lab','action','root','prevent','follow','evidence','notes'];
  k text;
begin
  if jsonb_typeof(p_data) <> 'object' or pg_column_size(p_data) >= 20000 then
    raise exception 'record data must be an object under 20 kB' using errcode = '22023';
  end if;
  for k in select jsonb_object_keys(p_data) loop
    if not (k = any (allowed)) then
      raise exception 'unknown field in record data: %', k using errcode = '22023';
    end if;
    if jsonb_typeof(p_data -> k) <> 'string' or length(p_data ->> k) > 1200 then
      raise exception 'field % must be a string up to 1200 characters', k using errcode = '22023';
    end if;
  end loop;
  if coalesce(p_data ->> 'date', '') <> p_date::text then
    raise exception 'data.date must equal record_date' using errcode = '22023';
  end if;
  if length(trim(coalesce(p_data ->> 'station', ''))) = 0 or length(trim(coalesce(p_data ->> 'by', ''))) = 0 then
    raise exception 'station and recorded-by are required' using errcode = '22023';
  end if;
end $$;

create or replace function public.records_before_insert() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  perform public.check_record_data(new.data, new.record_date);
  if not exists (select 1 from public.outlets o where o.id = new.outlet_id and o.property_id = new.property_id and o.active) then
    raise exception 'outlet does not belong to the property' using errcode = '22023';
  end if;
  new.record_no := public.next_record_no();
  new.created_by := auth.uid();
  new.status := 'submitted';
  new.current_version := 1;
  new.is_deviation := coalesce(new.data ->> 'result', '') like 'Deviation%';
  new.created_at := now();
  new.voided_reason := null;
  return new;
end $$;
create trigger records_before_insert_trg before insert on public.haccp_records
  for each row execute function public.records_before_insert();

create or replace function public.append_version(p_record uuid, p_version integer, p_data jsonb, p_by uuid, p_reason text)
returns void language plpgsql security definer set search_path = '' as $$
declare
  v_prev text;
  v_at timestamptz := clock_timestamp();
begin
  select v.hash into v_prev from public.haccp_record_versions v where v.record_id = p_record order by v.version desc limit 1;
  v_prev := coalesce(v_prev, 'GENESIS');
  insert into public.haccp_record_versions (record_id, version, data, changed_by, changed_at, reason, prev_hash, hash)
  values (p_record, p_version, p_data, p_by, v_at, p_reason, v_prev,
    encode(sha256(convert_to(v_prev || '|' || p_record::text || '|' || p_version::text || '|' || p_data::text || '|' || p_by::text || '|' || extract(epoch from v_at)::text, 'UTF8')), 'hex'));
end $$;
revoke all on function public.append_version(uuid, integer, jsonb, uuid, text) from public, anon, authenticated;

create or replace function public.records_after_insert() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  perform public.append_version(new.id, 1, new.data, new.created_by, 'initial entry');
  return null;
end $$;
create trigger records_after_insert_trg after insert on public.haccp_records
  for each row execute function public.records_after_insert();

create or replace function public.ca_before_insert() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if not exists (select 1 from public.haccp_records r where r.id = new.record_id and r.property_id = new.property_id) then
    raise exception 'corrective action must belong to a record of the same property' using errcode = '22023';
  end if;
  if not exists (select 1 from public.memberships m where m.user_id = new.owner_user and m.property_id = new.property_id and m.active) then
    raise exception 'action owner must be an active member of the property' using errcode = '22023';
  end if;
  new.created_by := auth.uid();
  new.status := 'open';
  new.verified_by := null; new.closed_by := null; new.closed_at := null;
  return new;
end $$;
create trigger ca_before_insert_trg before insert on public.corrective_actions
  for each row execute function public.ca_before_insert();
