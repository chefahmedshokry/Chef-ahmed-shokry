-- PROPOSAL FOR REVIEW. Not in supabase/migrations on purpose: nothing applies it automatically.
-- "Now" is the database clock converted to the property's time zone (properties.timezone, default
-- Africa/Cairo), with 5 minutes of device clock tolerance. Checked: record_date, data.time,
-- data.checkTime, data.prepared. Planned future dates (expiry, discard, due dates) are not limited.
-- created_at / updated_at sent by an API role are replaced by the server clock.
-- Existing rows are not touched. An amendment is checked only for the values it changes, so old records
-- with other formats stay amendable. time and checkTime are read on record_date itself.
-- BEFORE applying, set each property's time zone; a wrong zone rejects correct entries:
--   select id, name, country_code, timezone from public.properties order by name;
begin;

create or replace function public.local_horizon(p_now timestamptz, p_tz text) returns timestamp
language sql stable set search_path = '' as $$
  select greatest(p_now at time zone p_tz, ((p_now - interval '1 hour') at time zone p_tz) + interval '1 hour')
    + interval '5 minutes'
$$;

create or replace function public.check_record_times() returns trigger
language plpgsql security definer set search_path = '' as $$
declare
  v_tz text;
  v_now timestamp;
  k text;
  v text;
begin
  select p.timezone into v_tz from public.properties p where p.id = new.property_id;
  v_now := public.local_horizon(now(), coalesce(v_tz, 'UTC'));
  if (tg_op = 'INSERT' or new.record_date is distinct from old.record_date)
     and new.record_date > (now() at time zone coalesce(v_tz, 'UTC') + interval '5 minutes')::date then
    raise exception 'record date cannot be in the future' using errcode = '22023';
  end if;
  foreach k in array array['time', 'checkTime'] loop
    v := coalesce(new.data ->> k, '');
    if v = '' then continue; end if;
    if tg_op = 'UPDATE' and new.record_date = old.record_date and v = old.data ->> k then continue; end if;
    if v !~ '^([01][0-9]|2[0-3]):[0-5][0-9](:[0-5][0-9])?$' then
      raise exception 'field % must be a time (HH:MM)', k using errcode = '22023';
    end if;
    if new.record_date + v::time > v_now then
      raise exception 'field % cannot be in the future', k using errcode = '22023';
    end if;
  end loop;
  v := coalesce(new.data ->> 'prepared', '');
  if v <> '' and (tg_op = 'INSERT' or v is distinct from old.data ->> 'prepared') then
    if v !~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}(T([01][0-9]|2[0-3]):[0-5][0-9](:[0-5][0-9])?)?$' then
      raise exception 'field prepared must be a date or date and time' using errcode = '22023';
    end if;
    if v::timestamp > v_now then
      raise exception 'field prepared cannot be in the future' using errcode = '22023';
    end if;
  end if;
  return new;
end $$;
revoke all on function public.check_record_times() from public, anon, authenticated, service_role;
create trigger records_times_check before insert or update of data, record_date on public.haccp_records
  for each row execute function public.check_record_times();

-- Only API roles are overridden, so that a restore or an approved data migration keeps its history.
create or replace function public.server_created_at() returns trigger
language plpgsql set search_path = '' as $$
begin
  if current_user in ('anon', 'authenticated', 'service_role') then
    new.created_at := case when tg_op = 'INSERT' then now() else old.created_at end;
  end if;
  return new;
end $$;

create or replace function public.server_updated_at() returns trigger
language plpgsql set search_path = '' as $$
begin
  if current_user in ('anon', 'authenticated', 'service_role') then
    new.updated_at := now();
    if tg_table_name = 'site_settings' then new.updated_by := auth.uid();
    else new.edited_by := auth.uid();
    end if;
  end if;
  return new;
end $$;

revoke all on function public.local_horizon(timestamptz, text), public.server_created_at(), public.server_updated_at()
  from public, anon, authenticated, service_role;

do $$
declare t text;
begin
  foreach t in array array['properties', 'outlets', 'profiles', 'memberships', 'corrective_actions'] loop
    execute format('create trigger %I before insert or update on public.%I for each row execute function public.server_created_at()',
                   t || '_server_time', t);
  end loop;
  foreach t in array array['site_settings', 'content_drafts'] loop
    execute format('create trigger %I before insert or update on public.%I for each row execute function public.server_updated_at()',
                   t || '_server_time', t);
  end loop;
end $$;

commit;
