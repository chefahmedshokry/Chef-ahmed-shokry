-- Audited workflow functions (the only way records and corrective actions change) and dashboard views.

create or replace function public._can_see_property_admin(p uuid) returns boolean
language sql stable security definer set search_path = '' as $$
  select public.is_owner() or public.has_role(p, array['admin', 'food_safety_manager']::public.app_role[])
$$;

-- Amend a record: creates a NEW version, resets the record to "submitted" so it must be re-reviewed.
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
    if not v_fsm then raise exception 'only a Food Safety Manager can amend an approved record' using errcode = '42501'; end if;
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

-- Independent review. Separation of duties: the reviewer cannot be the author or the last editor,
-- and a deviation needs a Food Safety Manager.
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
    raise exception 'only a supervisor or Food Safety Manager can review records' using errcode = '42501';
  end if;
  select v.changed_by into v_last_editor from public.haccp_record_versions v where v.record_id = p_id and v.version = r.current_version;
  if auth.uid() = r.created_by or auth.uid() = v_last_editor then
    raise exception 'you cannot review a record you created or last edited' using errcode = '42501';
  end if;
  if r.is_deviation and not public.has_role_for_outlet(r.property_id, r.outlet_id, array['food_safety_manager']::public.app_role[]) then
    raise exception 'a deviation must be reviewed by a Food Safety Manager' using errcode = '42501';
  end if;
  insert into public.record_reviews (record_id, version, decision, reviewer, comment)
  values (p_id, r.current_version, p_decision, auth.uid(), coalesce(p_comment, ''));
  perform set_config('app.workflow', 'on', true);
  update public.haccp_records set status = case p_decision when 'approved' then 'approved'::public.record_status else 'rejected'::public.record_status end where id = p_id;
  perform set_config('app.workflow', 'off', true);
end $$;

-- Void (never delete): Food Safety Manager only, with a reason. The record and all versions stay.
create or replace function public.void_record(p_id uuid, p_reason text) returns void
language plpgsql security definer set search_path = '' as $$
declare r public.haccp_records;
begin
  select * into r from public.haccp_records where id = p_id for update;
  if not found then raise exception 'record not found' using errcode = 'P0002'; end if;
  if not public.has_role_for_outlet(r.property_id, r.outlet_id, array['food_safety_manager']::public.app_role[]) then
    raise exception 'only a Food Safety Manager can void a record' using errcode = '42501';
  end if;
  if r.status = 'voided' then raise exception 'record already voided' using errcode = '22023'; end if;
  if length(trim(coalesce(p_reason, ''))) < 5 then raise exception 'a void reason of at least 5 characters is required' using errcode = '22023'; end if;
  perform set_config('app.workflow', 'on', true);
  update public.haccp_records set status = 'voided', voided_reason = trim(p_reason) where id = p_id;
  perform set_config('app.workflow', 'off', true);
end $$;

-- Corrective action life cycle: open -> in_progress -> verified -> closed.
create or replace function public.advance_corrective_action(p_id uuid, p_to public.action_status, p_note text default '') returns void
language plpgsql security definer set search_path = '' as $$
declare
  c public.corrective_actions;
  r public.haccp_records;
  v_sup boolean;
  v_fsm boolean;
begin
  select * into c from public.corrective_actions where id = p_id for update;
  if not found then raise exception 'corrective action not found' using errcode = 'P0002'; end if;
  select * into r from public.haccp_records where id = c.record_id;
  if not found or r.property_id <> c.property_id then raise exception 'corrective action record/property mismatch' using errcode = '23503'; end if;
  v_sup := public.has_role_for_outlet(r.property_id, r.outlet_id, array['supervisor', 'food_safety_manager']::public.app_role[]);
  v_fsm := public.has_role_for_outlet(r.property_id, r.outlet_id, array['food_safety_manager']::public.app_role[]);
  perform set_config('app.workflow', 'on', true);
  if c.status = 'open' and p_to = 'in_progress' then
    if not (auth.uid() = c.owner_user or v_sup) then raise exception 'not allowed' using errcode = '42501'; end if;
    update public.corrective_actions set status = 'in_progress' where id = p_id;
  elsif c.status = 'in_progress' and p_to = 'verified' then
    if not v_sup or auth.uid() = c.owner_user then
      raise exception 'verification must be done by a supervisor or Food Safety Manager who is not the action owner' using errcode = '42501';
    end if;
    if length(trim(coalesce(p_note, ''))) < 5 then raise exception 'an effectiveness check of at least 5 characters is required' using errcode = '22023'; end if;
    update public.corrective_actions set status = 'verified', verified_by = auth.uid(), effectiveness_check = trim(p_note) where id = p_id;
  elsif c.status = 'verified' and p_to = 'closed' then
    if not v_fsm then raise exception 'only a Food Safety Manager can close a corrective action' using errcode = '42501'; end if;
    update public.corrective_actions set status = 'closed', closed_by = auth.uid(), closed_at = now() where id = p_id;
  else
    raise exception 'transition % -> % is not allowed', c.status, p_to using errcode = '22023';
  end if;
  perform set_config('app.workflow', 'off', true);
end $$;

revoke all on function public._can_see_property_admin(uuid),
  public.amend_record(uuid, jsonb, text),
  public.review_record(uuid, public.review_decision, text),
  public.void_record(uuid, text),
  public.advance_corrective_action(uuid, public.action_status, text)
  from public, anon, authenticated;
grant execute on function public.amend_record(uuid, jsonb, text),
  public.review_record(uuid, public.review_decision, text),
  public.void_record(uuid, text),
  public.advance_corrective_action(uuid, public.action_status, text) to authenticated;

-- ---------------------------------------------------------------- dashboard views (respect the caller's RLS)
create view public.v_record_day_summary with (security_invoker = true) as
select property_id, record_date,
       count(*) as total,
       count(*) filter (where is_deviation) as deviations,
       count(*) filter (where status = 'submitted') as pending_review,
       count(*) filter (where status = 'approved') as approved,
       count(*) filter (where status = 'rejected') as rejected,
       count(*) filter (where status = 'voided') as voided
from public.haccp_records
group by property_id, record_date;

create view public.v_corrective_actions_status with (security_invoker = true) as
select id, record_id, property_id, description, owner_user, due_at, status,
       (status <> 'closed' and due_at < now()) as overdue
from public.corrective_actions;

grant select on public.v_record_day_summary, public.v_corrective_actions_status to authenticated;
