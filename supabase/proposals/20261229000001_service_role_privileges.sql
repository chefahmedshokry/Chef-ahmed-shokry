-- PROPOSAL FOR REVIEW. Not in supabase/migrations on purpose: nothing applies it automatically.
-- service_role bypasses row security, so grants are its only boundary. Nothing in this repository
-- uses it. This only REMOVES privileges and is safe to run twice.
begin;

-- History is written only by the database's own SECURITY DEFINER functions.
revoke insert, update, delete, truncate, references, trigger
  on public.audit_log, public.haccp_record_versions, public.record_reviews from service_role;

-- Records and corrective actions change only through the audited workflow functions.
revoke insert, update, delete, truncate, references, trigger
  on public.haccp_records, public.corrective_actions from service_role;

-- Master data: administrative insert/update/delete stays as it is today; bulk and schema powers go.
revoke truncate, references, trigger on public.properties, public.outlets, public.profiles, public.memberships,
  public.record_types, public.site_settings, public.content_drafts from service_role;

revoke insert, update, delete, truncate, references, trigger
  on public.v_record_day_summary, public.v_corrective_actions_status from service_role, anon, authenticated;

revoke all on sequence public.audit_log_id_seq, public.haccp_record_versions_id_seq,
  public.record_reviews_id_seq from anon, authenticated, service_role;
revoke all on sequence public.record_no_seq from service_role;

-- Internal and trigger functions are not an API.
revoke execute on function
  public.append_version(uuid, integer, jsonb, uuid, text), public.next_record_no(), public.check_record_data(jsonb, date),
  public.audit_row(), public.records_before_insert(), public.records_after_insert(), public.ca_before_insert(),
  public.handle_new_user(), public.forbid_change(), public.require_workflow(), public.shares_property(uuid),
  public._can_see_property_admin(uuid), public.profiles_guard(), public.memberships_guard(),
  public.amend_record(uuid, jsonb, text), public.review_record(uuid, public.review_decision, text),
  public.void_record(uuid, text), public.advance_corrective_action(uuid, public.action_status, text),
  public.verify_audit_chain(), public.verify_record_version_chain(uuid)
  from service_role;

-- PostgreSQL 17 added MAINTAIN (vacuum, reindex, lock); it is not needed either.
do $$
declare t text;
begin
  if current_setting('server_version_num')::int >= 170000 then
    foreach t in array array['properties', 'outlets', 'profiles', 'memberships', 'record_types', 'haccp_records',
      'haccp_record_versions', 'record_reviews', 'corrective_actions', 'site_settings', 'content_drafts', 'audit_log'] loop
      execute format('revoke maintain on public.%I from service_role', t);
    end loop;
  end if;
end $$;

commit;
