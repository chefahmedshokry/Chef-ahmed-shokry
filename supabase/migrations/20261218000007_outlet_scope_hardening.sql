-- Outlet-scope authorization hardening.
-- Apply after migrations 01-06. Property-wide memberships (outlet_id IS NULL)
-- retain property-wide access; outlet-scoped memberships are limited to their outlet.

create or replace function public.has_role_for_record(p_record uuid, p_roles public.app_role[])
returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (
    select 1
    from public.haccp_records r
    where r.id = p_record
      and public.has_role_for_outlet(r.property_id, r.outlet_id, p_roles)
  )
$$;

revoke all on function public.has_role_for_record(uuid, public.app_role[]) from public, anon, authenticated;
grant execute on function public.has_role_for_record(uuid, public.app_role[]) to authenticated;

-- Outlet-scoped users must not see sibling outlets or manage property-wide memberships.
drop policy if exists outlets_read on public.outlets;
create policy outlets_read on public.outlets for select to authenticated
  using (
    public.is_owner()
    or exists (
      select 1 from public.memberships m
      join public.profiles p on p.id = m.user_id
      where m.user_id = auth.uid()
        and m.property_id = outlets.property_id
        and (m.outlet_id is null or m.outlet_id = outlets.id)
        and m.active and p.active
    )
  );

drop policy if exists profiles_update on public.profiles;
create policy profiles_update on public.profiles for update to authenticated
  using (
    id = auth.uid() or public.is_owner()
    or exists (
      select 1 from public.memberships target
      where target.user_id = profiles.id
        and public.has_role_for_outlet(target.property_id, null, array['admin']::public.app_role[])
    )
  )
  with check (
    id = auth.uid() or public.is_owner()
    or exists (
      select 1 from public.memberships target
      where target.user_id = profiles.id
        and public.has_role_for_outlet(target.property_id, null, array['admin']::public.app_role[])
    )
  );

drop policy if exists memberships_read on public.memberships;
create policy memberships_read on public.memberships for select to authenticated
  using (
    user_id = auth.uid() or public.is_owner()
    or public.has_role_for_outlet(property_id, outlet_id, array['admin', 'food_safety_manager']::public.app_role[])
  );

drop policy if exists memberships_insert on public.memberships;
create policy memberships_insert on public.memberships for insert to authenticated
  with check (
    public.is_owner()
    or (user_id <> auth.uid()
        and public.has_role_for_outlet(property_id, null, array['admin']::public.app_role[]))
  );

drop policy if exists memberships_update on public.memberships;
create policy memberships_update on public.memberships for update to authenticated
  using (
    public.is_owner()
    or (user_id <> auth.uid()
        and public.has_role_for_outlet(property_id, null, array['admin']::public.app_role[]))
  )
  with check (
    public.is_owner()
    or (user_id <> auth.uid()
        and public.has_role_for_outlet(property_id, null, array['admin']::public.app_role[]))
  );

drop policy if exists records_read on public.haccp_records;
create policy records_read on public.haccp_records for select to authenticated
  using (
    public.is_owner()
    or (
      created_by = auth.uid()
      and public.has_role_for_outlet(property_id, outlet_id,
        array['employee', 'supervisor', 'food_safety_manager', 'admin']::public.app_role[])
    )
    or public.has_role_for_outlet(property_id, outlet_id,
         array['supervisor', 'food_safety_manager', 'admin']::public.app_role[])
  );

drop policy if exists ca_read on public.corrective_actions;
create policy ca_read on public.corrective_actions for select to authenticated
  using (
    public.is_owner()
    or (
      public.has_role_for_record(record_id,
        array['employee', 'supervisor', 'food_safety_manager', 'admin']::public.app_role[])
      and (owner_user = auth.uid() or created_by = auth.uid())
    )
    or public.has_role_for_record(record_id,
         array['supervisor', 'food_safety_manager', 'admin']::public.app_role[])
  );

drop policy if exists ca_insert on public.corrective_actions;
create policy ca_insert on public.corrective_actions for insert to authenticated
  with check (
    created_by = auth.uid() and status = 'open'
    and exists (
      select 1 from public.haccp_records r
      where r.id = corrective_actions.record_id
        and r.property_id = corrective_actions.property_id
        and public.has_role_for_outlet(r.property_id, r.outlet_id,
             array['supervisor', 'food_safety_manager']::public.app_role[])
    )
  );

-- Corrective-action assignment must be compatible with the source record's outlet.
create or replace function public.ca_before_insert() returns trigger
language plpgsql security definer set search_path = '' as $$
declare
  v_outlet uuid;
begin
  select r.outlet_id into v_outlet
  from public.haccp_records r
  where r.id = new.record_id and r.property_id = new.property_id;
  if not found then
    raise exception 'corrective action must belong to a record of the same property' using errcode = '22023';
  end if;
  if not exists (
    select 1 from public.memberships m
    join public.profiles p on p.id = m.user_id
    where m.user_id = new.owner_user and m.property_id = new.property_id
      and (m.outlet_id is null or m.outlet_id = v_outlet)
      and m.active and p.active
  ) then
    raise exception 'action owner must be an active member of the record outlet' using errcode = '22023';
  end if;
  new.created_by := auth.uid();
  new.status := 'open';
  new.verified_by := null; new.closed_by := null; new.closed_at := null;
  return new;
end $$;
revoke all on function public.ca_before_insert() from public, anon, authenticated;

-- Workflow functions evaluate the role against the record's actual outlet.
create or replace function public.amend_record(p_id uuid, p_data jsonb, p_reason text) returns void
language plpgsql security definer set search_path = '' as $$
declare
  r public.haccp_records;
  v_fsm boolean;
begin
  select * into r from public.haccp_records where id = p_id for update;
  if not found then raise exception 'record not found' using errcode = 'P0002'; end if;
  if r.status = 'voided' then raise exception 'voided records cannot be amended' using errcode = '42501'; end if;
  if length(trim(coalesce(p_reason, ''))) < 5 then raise exception 'an amendment reason of at least 5 characters is required' using errcode = '22023'; end if;
  v_fsm := public.has_role_for_outlet(r.property_id, r.outlet_id, array['food_safety_manager']::public.app_role[]);
  if r.status = 'approved' then
    if not v_fsm then raise exception 'only a Food Safety Manager for this outlet can amend an approved record' using errcode = '42501'; end if;
  else
    if not (v_fsm or (auth.uid() = r.created_by and public.has_role_for_outlet(r.property_id, r.outlet_id,
          array['employee', 'supervisor', 'food_safety_manager', 'admin']::public.app_role[]))) then
      raise exception 'not allowed to amend this record' using errcode = '42501';
    end if;
  end if;
  perform public.check_record_data(p_data, r.record_date);
  perform set_config('app.workflow', 'on', true);
  update public.haccp_records
     set data = p_data, current_version = r.current_version + 1, status = 'submitted',
         is_deviation = coalesce(p_data ->> 'result', '') like 'Deviation%'
   where id = p_id;
  perform set_config('app.workflow', 'off', true);
  perform public.append_version(p_id, r.current_version + 1, p_data, auth.uid(), trim(p_reason));
end $$;

create or replace function public.review_record(p_id uuid, p_decision public.review_decision, p_comment text default '') returns void
language plpgsql security definer set search_path = '' as $$
declare
  r public.haccp_records;
  v_last_editor uuid;
begin
  select * into r from public.haccp_records where id = p_id for update;
  if not found then raise exception 'record not found' using errcode = 'P0002'; end if;
  if r.status <> 'submitted' then raise exception 'only submitted records can be reviewed (status: %)', r.status using errcode = '22023'; end if;
  if not public.has_role_for_outlet(r.property_id, r.outlet_id, array['supervisor', 'food_safety_manager']::public.app_role[]) then
    raise exception 'only a supervisor or Food Safety Manager assigned to this outlet can review records' using errcode = '42501';
  end if;
  select v.changed_by into v_last_editor from public.haccp_record_versions v where v.record_id = p_id and v.version = r.current_version;
  if auth.uid() = r.created_by or auth.uid() = v_last_editor then
    raise exception 'you cannot review a record you created or last edited' using errcode = '42501';
  end if;
  if r.is_deviation and not public.has_role_for_outlet(r.property_id, r.outlet_id, array['food_safety_manager']::public.app_role[]) then
    raise exception 'a deviation must be reviewed by a Food Safety Manager assigned to this outlet' using errcode = '42501';
  end if;
  insert into public.record_reviews (record_id, version, decision, reviewer, comment)
  values (p_id, r.current_version, p_decision, auth.uid(), coalesce(p_comment, ''));
  perform set_config('app.workflow', 'on', true);
  update public.haccp_records set status = case p_decision when 'approved' then 'approved'::public.record_status else 'rejected'::public.record_status end where id = p_id;
  perform set_config('app.workflow', 'off', true);
end $$;

create or replace function public.void_record(p_id uuid, p_reason text) returns void
language plpgsql security definer set search_path = '' as $$
declare r public.haccp_records;
begin
  select * into r from public.haccp_records where id = p_id for update;
  if not found then raise exception 'record not found' using errcode = 'P0002'; end if;
  if not public.has_role_for_outlet(r.property_id, r.outlet_id, array['food_safety_manager']::public.app_role[]) then
    raise exception 'only a Food Safety Manager assigned to this outlet can void a record' using errcode = '42501';
  end if;
  if r.status = 'voided' then raise exception 'record already voided' using errcode = '22023'; end if;
  if length(trim(coalesce(p_reason, ''))) < 5 then raise exception 'a void reason of at least 5 characters is required' using errcode = '22023'; end if;
  perform set_config('app.workflow', 'on', true);
  update public.haccp_records set status = 'voided', voided_reason = trim(p_reason) where id = p_id;
  perform set_config('app.workflow', 'off', true);
end $$;

create or replace function public.advance_corrective_action(p_id uuid, p_to public.action_status, p_note text default '') returns void
language plpgsql security definer set search_path = '' as $$
declare
  c public.corrective_actions;
  v_outlet uuid;
  v_sup boolean;
  v_fsm boolean;
  v_owner_active boolean;
begin
  select * into c from public.corrective_actions where id = p_id for update;
  if not found then raise exception 'corrective action not found' using errcode = 'P0002'; end if;
  select r.outlet_id into v_outlet from public.haccp_records r
  where r.id = c.record_id and r.property_id = c.property_id;
  if not found then raise exception 'source record not found' using errcode = '22023'; end if;
  v_sup := public.has_role_for_outlet(c.property_id, v_outlet, array['supervisor', 'food_safety_manager']::public.app_role[]);
  v_fsm := public.has_role_for_outlet(c.property_id, v_outlet, array['food_safety_manager']::public.app_role[]);
  v_owner_active := public.has_role_for_outlet(c.property_id, v_outlet,
    array['employee', 'supervisor', 'food_safety_manager', 'admin']::public.app_role[]);
  perform set_config('app.workflow', 'on', true);
  if c.status = 'open' and p_to = 'in_progress' then
    if not ((auth.uid() = c.owner_user and v_owner_active) or v_sup) then
      raise exception 'not allowed: action owner must remain an active member of this outlet' using errcode = '42501';
    end if;
    update public.corrective_actions set status = 'in_progress' where id = p_id;
  elsif c.status = 'in_progress' and p_to = 'verified' then
    if not v_sup or auth.uid() = c.owner_user then
      raise exception 'verification must be done by a supervisor or Food Safety Manager for this outlet who is not the action owner' using errcode = '42501';
    end if;
    if length(trim(coalesce(p_note, ''))) < 5 then raise exception 'an effectiveness check of at least 5 characters is required' using errcode = '22023'; end if;
    update public.corrective_actions set status = 'verified', verified_by = auth.uid(), effectiveness_check = trim(p_note) where id = p_id;
  elsif c.status = 'verified' and p_to = 'closed' then
    if not v_fsm then raise exception 'only a Food Safety Manager for this outlet can close a corrective action' using errcode = '42501'; end if;
    update public.corrective_actions set status = 'closed', closed_by = auth.uid(), closed_at = now() where id = p_id;
  else
    raise exception 'transition % -> % is not allowed', c.status, p_to using errcode = '22023';
  end if;
  perform set_config('app.workflow', 'off', true);
end $$;

-- Record-version integrity checks are also scoped to the record's outlet.
create or replace function public.verify_record_version_chain(p_record uuid)
returns integer
language plpgsql stable security definer set search_path = '' as $$
declare
  r record;
  v_prev text := 'GENESIS';
  v_expected text;
  v_next integer := 1;
begin
  if not public.is_owner() and not public.has_role_for_record(p_record, array['food_safety_manager']::public.app_role[]) then
    raise exception 'not allowed' using errcode = '42501';
  end if;
  for r in
    select version, data, changed_by, changed_at, prev_hash, hash
    from public.haccp_record_versions
    where record_id = p_record
    order by version
  loop
    if r.version <> v_next then return v_next; end if;
    v_expected := encode(sha256(convert_to(
      v_prev || '|' || p_record::text || '|' || r.version::text || '|' ||
      r.data::text || '|' || r.changed_by::text || '|' ||
      extract(epoch from r.changed_at)::text, 'UTF8')), 'hex');
    if r.prev_hash <> v_prev or r.hash <> v_expected then return r.version; end if;
    v_prev := r.hash;
    v_next := v_next + 1;
  end loop;
  if v_next = 1 then return 1; end if;
  return null;
end $$;

revoke all on function public.amend_record(uuid, jsonb, text),
  public.review_record(uuid, public.review_decision, text),
  public.void_record(uuid, text),
  public.advance_corrective_action(uuid, public.action_status, text),
  public.verify_record_version_chain(uuid)
  from public, anon, authenticated;
grant execute on function public.amend_record(uuid, jsonb, text),
  public.review_record(uuid, public.review_decision, text),
  public.void_record(uuid, text),
  public.advance_corrective_action(uuid, public.action_status, text),
  public.verify_record_version_chain(uuid)
  to authenticated;

-- The global audit trail is deliberately owner-only; property-level roles must not
-- infer activity in sibling outlets from the shared audit stream.
drop policy if exists audit_read on public.audit_log;
create policy audit_read on public.audit_log for select to authenticated using (public.is_owner());
