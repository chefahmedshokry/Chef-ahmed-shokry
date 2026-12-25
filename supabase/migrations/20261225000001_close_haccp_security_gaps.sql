-- HACCP security gap closure, additive and backward-compatible.
-- Requires migrations 20261218000001 through 20261218000007.
-- Validate only in disposable local PostgreSQL before any production approval.
begin;

-- Enforce that an outlet belongs to the same property as its membership.
do $guard$
begin
  if exists (
    select 1 from public.memberships m
    join public.outlets o on o.id = m.outlet_id
    where m.outlet_id is not null and m.property_id <> o.property_id
  ) then
    raise exception 'HACCP migration blocked: existing memberships contain outlet/property mismatches; reconcile them before retrying';
  end if;
end $guard$;
alter table public.outlets
  add constraint outlets_property_id_id_unique unique (property_id, id);
alter table public.memberships
  add constraint memberships_outlet_property_fk
  foreign key (property_id, outlet_id)
  references public.outlets (property_id, id);

-- Global profile activation is owner-only; property admins manage membership.active.
create or replace function public.profiles_guard() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if new.id is distinct from old.id then
    raise exception 'profile id is immutable' using errcode = '42501';
  end if;
  if new.active is distinct from old.active and not public.is_owner() then
    raise exception 'only the owner with AAL2 may change global account activation' using errcode = '42501';
  end if;
  return new;
end $$;
revoke all on function public.profiles_guard() from public, anon, authenticated;

-- Keep this SECURITY DEFINER policy helper outside the PostgREST-exposed
-- public schema. Otherwise authenticated users could call it as an RPC boolean
-- oracle to enumerate profile UUIDs, even though profiles_read filters table rows.
create schema if not exists private;
revoke all on schema private from public, anon;
grant usage on schema private to authenticated;
create or replace function private.can_view_colleague_profile(p_target uuid)
returns boolean
language sql stable security definer set search_path = '' as $function$
  select exists (
    select 1
    from public.memberships viewer
    join public.profiles viewer_profile
      on viewer_profile.id = viewer.user_id and viewer_profile.active
    join public.memberships target
      on target.property_id = viewer.property_id
    join public.profiles target_profile
      on target_profile.id = target.user_id and target_profile.active
    where viewer.user_id = auth.uid()
      and target.user_id = p_target
      and viewer.active and target.active
      and (
        viewer.outlet_id is null
        or target.outlet_id is null
        or viewer.outlet_id = target.outlet_id
      )
  )
$function$;
revoke all on function private.can_view_colleague_profile(uuid) from public, anon;
grant execute on function private.can_view_colleague_profile(uuid) to authenticated;

-- Keep a disabled member's profile visible to the administrator who manages
-- that membership. Otherwise the administrator loses read access immediately
-- after deactivation because active-membership sharing no longer applies.
drop policy if exists profiles_read on public.profiles;
create policy profiles_read on public.profiles for select to authenticated
  using (
    id = auth.uid()
    or private.can_view_colleague_profile(id)
    or public.is_owner()
    or exists (
      select 1
      from public.memberships target
      where target.user_id = profiles.id
        and public.has_role_for_outlet(
          target.property_id, target.outlet_id, array['admin']::public.app_role[]
        )
    )
  );

-- Profile attributes are global across properties. Members edit their own profile;
-- only the global owner may edit another user's profile. Property admins manage
-- membership.active instead of changing shared global profile data.
drop policy if exists profiles_update on public.profiles;
create policy profiles_update on public.profiles for update to authenticated
  using (id = auth.uid() or public.is_owner())
  with check (id = auth.uid() or public.is_owner());

-- The database, not the API caller, assigns and preserves membership grantor.
create or replace function public.memberships_guard() returns trigger
language plpgsql set search_path = '' as $$
begin
  if tg_op = 'INSERT' then
    new.granted_by := auth.uid();
  else
    new.granted_by := old.granted_by;
  end if;
  return new;
end $$;
revoke all on function public.memberships_guard() from public, anon, authenticated;
drop trigger if exists memberships_guard_trg on public.memberships;
create trigger memberships_guard_trg
before insert or update on public.memberships
for each row execute function public.memberships_guard();

-- Hash format versioning preserves existing v1 history while all new rows use v2.
alter table public.haccp_record_versions
  add column hash_version smallint not null default 1 check (hash_version in (1, 2));
alter table public.audit_log
  add column hash_version smallint not null default 1 check (hash_version in (1, 2));
-- Backfill existing rows as v1, but ensure every future implicit insert is v2.
alter table public.haccp_record_versions alter column hash_version set default 2;
-- Preserve outlet scope in new audit entries; historical V1 rows remain NULL.
alter table public.audit_log add column outlet_id uuid;
alter table public.audit_log alter column hash_version set default 2;

create or replace function public.append_version(
  p_record uuid, p_version integer, p_data jsonb, p_by uuid, p_reason text
) returns void
language plpgsql security definer set search_path = '' as $$
declare
  v_prev text;
  v_at timestamptz := clock_timestamp();
  v_reason text := trim(coalesce(p_reason, ''));
  v_hash text;
begin
  if length(v_reason) < 5 then
    raise exception 'version reason must contain at least 5 characters' using errcode = '22023';
  end if;
  select v.hash into v_prev from public.haccp_record_versions v
  where v.record_id = p_record order by v.version desc limit 1;
  v_prev := coalesce(v_prev, 'GENESIS');
  v_hash := encode(sha256(convert_to(
    v_prev || '|v2|' || p_record::text || '|' || p_version::text || '|' ||
    p_data::text || '|' || p_by::text || '|' || v_reason || '|' ||
    extract(epoch from v_at)::text, 'UTF8')), 'hex');
  insert into public.haccp_record_versions
    (record_id, version, data, changed_by, changed_at, reason, prev_hash, hash, hash_version)
  values (p_record, p_version, p_data, p_by, v_at, v_reason, v_prev, v_hash, 2);
end $$;
revoke all on function public.append_version(uuid, integer, jsonb, uuid, text)
  from public, anon, authenticated;

-- V2 audit digest includes property_id and the application membership role.
create or replace function public.audit_row() returns trigger
language plpgsql security definer set search_path = '' as $$
declare
  j_new jsonb := case when tg_op = 'DELETE' then null else to_jsonb(new) end;
  j_old jsonb := case when tg_op = 'INSERT' then null else to_jsonb(old) end;
  j jsonb := coalesce(j_new, j_old);
  v_prop uuid;
  v_outlet uuid;
  v_prev text;
  v_at timestamptz := clock_timestamp();
  v_actor uuid := auth.uid();
  v_actor_role text;
  v_row text := coalesce(j ->> 'id', j ->> 'key', j ->> 'code', j ->> 'user_id');
  v_hash text;
begin
  v_prop := nullif(j ->> 'property_id', '')::uuid;
  v_outlet := nullif(j ->> 'outlet_id', '')::uuid;
  -- Property rows use their primary key as the property context.
  if v_prop is null and tg_table_name = 'properties' then
    v_prop := nullif(j ->> 'id', '')::uuid;
  end if;
  -- Outlet rows use their primary key as the outlet context.
  if v_outlet is null and tg_table_name = 'outlets' then
    v_outlet := nullif(j ->> 'id', '')::uuid;
  end if;
  -- Version, review and corrective-action rows inherit outlet context from their record.
  if tg_table_name in ('haccp_record_versions', 'record_reviews', 'corrective_actions')
     and (v_prop is null or v_outlet is null) then
    select coalesce(v_prop, r.property_id), coalesce(v_outlet, r.outlet_id)
      into v_prop, v_outlet
    from public.haccp_records r where r.id = (j ->> 'record_id')::uuid;
  end if;

  if public.is_owner() then
    -- Owner attribution requires the same AAL2-qualified identity used by authorization.
    v_actor_role := 'owner';
  elsif v_actor is not null then
    select m.role::text into v_actor_role
    from public.memberships m join public.profiles p on p.id = m.user_id
    where m.user_id = v_actor and m.property_id = v_prop
      and (m.outlet_id is null or (v_outlet is not null and m.outlet_id = v_outlet))
      and m.active and p.active
      and (m.role in ('employee', 'supervisor') or public.aal2())
    order by case m.role when 'admin' then 1 when 'food_safety_manager' then 2
      when 'supervisor' then 3 when 'employee' then 4 else 5 end
    limit 1;
    -- No cross-property fallback: without a row's property context the role
    -- is deliberately recorded as authenticated_user, not an unrelated role.
  end if;
  v_actor_role := coalesce(v_actor_role, case when v_actor is null then 'system' else 'authenticated_user' end);

  perform pg_advisory_xact_lock(7771001);
  select a.hash into v_prev from public.audit_log a order by a.id desc limit 1;
  v_prev := coalesce(v_prev, 'GENESIS');
  v_hash := encode(sha256(convert_to(
    v_prev || '|v2|' || coalesce(v_actor::text, '') || '|' || v_actor_role || '|' ||
    tg_op || '|' || tg_table_name || '|' || coalesce(v_row, '') || '|' ||
    coalesce(v_prop::text, '') || '|' || coalesce(v_outlet::text, '') || '|' || coalesce(j_new::text, '') || '|' ||
    coalesce(j_old::text, '') || '|' || extract(epoch from v_at)::text, 'UTF8')), 'hex');

  insert into public.audit_log
    (at, actor, actor_role, action, table_name, row_id, property_id, outlet_id,
     old_data, new_data, prev_hash, hash, hash_version)
  values (v_at, v_actor, v_actor_role, tg_op, tg_table_name, v_row, v_prop, v_outlet,
    j_old, j_new, v_prev, v_hash, 2);
  return null;
end $$;
revoke all on function public.audit_row() from public, anon, authenticated;

-- Owner-only global audit verifier supports historical v1 and current v2 rows.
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
revoke all on function public.verify_audit_chain() from public, anon, authenticated;
grant execute on function public.verify_audit_chain() to authenticated;

-- Per-record verifier binds reason in v2 while continuing to verify existing v1 rows.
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
revoke all on function public.verify_record_version_chain(uuid) from public, anon, authenticated;
grant execute on function public.verify_record_version_chain(uuid) to authenticated;


-- Corrective-action owners must be assigned within the record's outlet scope.
-- A property-wide membership (outlet_id NULL) or membership in the same outlet is valid.
create or replace function public.ca_before_insert() returns trigger
language plpgsql security definer set search_path = '' as $ca_scope$
declare
  r public.haccp_records;
begin
  select * into r from public.haccp_records
  where id = new.record_id and property_id = new.property_id;
  if not found then
    raise exception 'corrective action must belong to a record of the same property' using errcode = '22023';
  end if;
  if not exists (
    select 1 from public.memberships m
    join public.profiles p on p.id = m.user_id
    where m.user_id = new.owner_user and m.property_id = r.property_id
      and (m.outlet_id is null or m.outlet_id = r.outlet_id)
      and m.active and p.active
  ) then
    raise exception 'action owner must be an active member of the record outlet' using errcode = '22023';
  end if;
  new.created_by := auth.uid();
  new.status := 'open';
  new.verified_by := null;
  new.closed_by := null;
  new.closed_at := null;
  return new;
end $ca_scope$;
revoke all on function public.ca_before_insert() from public, anon, authenticated;

-- shares_property is no longer used by the outlet-aware profile policy.
-- Do not expose this SECURITY DEFINER relationship check as a PostgREST RPC.
revoke all on function public.shares_property(uuid) from public, anon, authenticated;

-- check_record_data is an internal validator called by SECURITY DEFINER workflow
-- routines. It is not an application RPC and should not expose its validation
-- schema to anonymous or authenticated callers.
revoke all on function public.check_record_data(jsonb, date) from public, anon, authenticated;

commit;
