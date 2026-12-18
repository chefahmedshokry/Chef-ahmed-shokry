-- Security hardening for HACCP. Safe to apply after migrations 01-05.
-- Reasserts the existing knowledge-library API grants; RLS remains the row-level boundary.

-- Trigger-only/internal routines must never be callable through the PostgREST API.
revoke all on function public.forbid_change() from public, anon, authenticated;
revoke all on function public.require_workflow() from public, anon, authenticated;
revoke all on function public.audit_row() from public, anon, authenticated;
revoke all on function public.handle_new_user() from public, anon, authenticated;
revoke all on function public.profiles_guard() from public, anon, authenticated;
revoke all on function public.records_before_insert() from public, anon, authenticated;
revoke all on function public.records_after_insert() from public, anon, authenticated;
revoke all on function public.ca_before_insert() from public, anon, authenticated;
revoke all on function public.append_version(uuid, integer, jsonb, uuid, text) from public, anon, authenticated;
revoke all on function public.next_record_no() from public, anon, authenticated;
revoke all on function public._can_see_property_admin(uuid) from public, anon, authenticated;

-- These helpers are intentionally callable only by authenticated API users.
revoke all on function public.aal2(), public.is_owner(),
  public.has_role(uuid, public.app_role[]),
  public.has_role_for_outlet(uuid, uuid, public.app_role[]),
  public.is_member(uuid), public.shares_property(uuid)
  from public, anon, authenticated;
grant execute on function public.aal2(), public.is_owner(),
  public.has_role(uuid, public.app_role[]),
  public.has_role_for_outlet(uuid, uuid, public.app_role[]),
  public.is_member(uuid), public.shares_property(uuid)
  to authenticated;

-- Workflow entry points are callable by authenticated users; their bodies enforce role,
-- MFA, ownership, state transitions and separation of duties.
revoke all on function public.amend_record(uuid, jsonb, text),
  public.review_record(uuid, public.review_decision, text),
  public.void_record(uuid, text),
  public.advance_corrective_action(uuid, public.action_status, text)
  from public, anon, authenticated;
grant execute on function public.amend_record(uuid, jsonb, text),
  public.review_record(uuid, public.review_decision, text),
  public.void_record(uuid, text),
  public.advance_corrective_action(uuid, public.action_status, text)
  to authenticated;

-- Keep the global audit-chain verifier owner-only: a property FSM/admin must not
-- be able to infer the integrity state of unrelated properties.
revoke all on function public.verify_audit_chain() from public, anon, authenticated;
grant execute on function public.verify_audit_chain() to authenticated;

-- Verify the per-record append-only version chain. NULL means intact; otherwise
-- return the first broken version number for that record.
create or replace function public.verify_record_version_chain(p_record uuid)
returns integer
language plpgsql stable security definer set search_path = '' as $$
declare
  r record;
  v_prev text := 'GENESIS';
  v_expected text;
  v_next integer := 1;
begin
  if not public.is_owner() and not public.has_role(
    (select property_id from public.haccp_records where id = p_record),
    array['food_safety_manager']::public.app_role[]
  ) then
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
    if r.prev_hash <> v_prev or r.hash <> v_expected then
      return r.version;
    end if;
    v_prev := r.hash;
    v_next := v_next + 1;
  end loop;
  if v_next = 1 then return 1; end if;
  return null;
end $$;
revoke all on function public.verify_record_version_chain(uuid) from public, anon, authenticated;
grant execute on function public.verify_record_version_chain(uuid) to authenticated;

-- Preserve the pre-existing public knowledge library after migration 02's former
-- schema-wide revocation. RLS policies remain the row-level authority.
grant select on public.knowledge_articles, public.knowledge_categories to anon, authenticated;
grant select, insert, update, delete on public.knowledge_articles, public.knowledge_categories to authenticated;
grant select on public.admin_roles to authenticated;

-- The insert trigger must call the now-private sequence routine. SECURITY DEFINER
-- keeps that internal call working without exposing next_record_no to API users.
create or replace function public.records_before_insert() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  perform public.check_record_data(new.data, new.record_date);
  if not exists (
    select 1 from public.outlets o
    where o.id = new.outlet_id and o.property_id = new.property_id and o.active
  ) then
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
revoke all on function public.records_before_insert() from public, anon, authenticated;

-- A global audit chain is owner-only; do not expose cross-property integrity state.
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
    v_expected := encode(sha256(convert_to(
      v_prev || '|' || coalesce(r.actor::text, '') || '|' || r.action || '|' ||
      r.table_name || '|' || coalesce(r.row_id, '') || '|' ||
      coalesce(r.new_data::text, '') || '|' || coalesce(r.old_data::text, '') || '|' ||
      extract(epoch from r.at)::text, 'UTF8')), 'hex');
    if r.prev_hash <> v_prev or r.hash <> v_expected then return r.id; end if;
    v_prev := r.hash;
  end loop;
  return null;
end $$;
revoke all on function public.verify_audit_chain() from public, anon, authenticated;
grant execute on function public.verify_audit_chain() to authenticated;

-- Ensure no direct access to the internal sequence.
revoke all on sequence public.record_no_seq from public, anon, authenticated;
