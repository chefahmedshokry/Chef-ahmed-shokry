-- Removes the future-time check and the server-owned time triggers. Stored data is not changed.
begin;
drop trigger if exists records_times_check on public.haccp_records;
do $$
declare t text;
begin
  foreach t in array array['properties', 'outlets', 'profiles', 'memberships', 'corrective_actions', 'site_settings', 'content_drafts'] loop
    execute format('drop trigger if exists %I on public.%I', t || '_server_time', t);
  end loop;
end $$;
drop function if exists public.check_record_times(), public.server_created_at(), public.server_updated_at(),
  public.local_horizon(timestamptz, text);
commit;
