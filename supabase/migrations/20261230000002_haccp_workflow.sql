-- Server-side validation, versioned workflow, separation of duties, privileges.
-- H1-H5, H12, H16, M2-M5, L1-L11. Local validation only.
begin;
set local lock_timeout = '10s';

alter table public.properties add column backdate_days integer not null default 7 check (backdate_days between 0 and 31);
alter table public.haccp_records add column client_id uuid;
alter table public.haccp_records add column superseded_by uuid references public.haccp_records(id);
create unique index haccp_records_client_idx on public.haccp_records (created_by, client_id) where client_id is not null;

-- Limits approved by the site's Food Safety Manager. None are shipped: without one, a temperature record
-- cannot be marked compliant.
create table public.critical_limits (
  id uuid primary key default gen_random_uuid(),
  property_id uuid not null references public.properties(id),
  outlet_id uuid,
  record_type text not null references public.record_types(code),
  parameter text not null default '' check (length(parameter) <= 200),
  unit text not null check (unit in ('C', 'F')),
  min_value numeric,
  max_value numeric,
  source text not null check (length(source) between 5 and 500),
  approved_by uuid not null references public.profiles(id),
  active boolean not null default true,
  created_at timestamptz not null default now(),
  check (min_value is not null or max_value is not null),
  check (min_value is null or max_value is null or min_value <= max_value),
  foreign key (property_id, outlet_id) references public.outlets (property_id, id)
);
alter table public.critical_limits enable row level security;
revoke all on public.critical_limits from anon, authenticated, service_role;
grant select on public.critical_limits to authenticated, service_role;
create policy limits_read on public.critical_limits for select to authenticated using (public.is_member(property_id));
create trigger critical_limits_audit after insert or update or delete on public.critical_limits
  for each row execute function public.audit_row();

-- Gap-free numbers per property: the counter rolls back with a rejected insert (L7).
create table private.record_counters (property_id uuid not null, day date not null, n integer not null, primary key (property_id, day));
revoke all on private.record_counters from public, anon, authenticated, service_role;
-- A short code that is unique per property; a prefix of the property id could collide between two properties.
create table private.property_codes (property_id uuid primary key, code integer generated always as identity unique);
revoke all on private.property_codes from public, anon, authenticated, service_role;

create or replace function private.num(p text) returns numeric
language sql immutable set search_path = '' as $$
  select (regexp_match(translate(coalesce(p, ''), '٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹−,٫', '01234567890123456789-..'),
    '^\s*([-+]?[0-9]{1,4}(?:\.[0-9]{1,3})?)\s*(?:°?\s*[CcFf])?\s*$'))[1]::numeric
$$;

create or replace function private.local_horizon(p_now timestamptz, p_tz text) returns timestamp
language sql stable set search_path = '' as $$
  select greatest(p_now at time zone p_tz, ((p_now - interval '1 hour') at time zone p_tz) + interval '1 hour')
    + interval '5 minutes'
$$;

-- Validates and normalises one record. Returns the data to store and whether it is a deviation.
create or replace function private.prepare_record(p_property uuid, p_outlet uuid, p_type text, p_date date, p_data jsonb,
  out data jsonb, out deviation boolean)
language plpgsql stable security definer set search_path = '' as $$
declare
  v_tz text; v_now timestamp; v_time time; v_check time; v_prep text; v_res text; v_unit text; v_val numeric;
  v_lim public.critical_limits; v_has_lim boolean; v_ref text; v_has_any boolean; v_out boolean := false; k text; v text;
  temp_types constant text[] := array['chiller_freezer_cold_room', 'cooking_core_temperature', 'cooling_blast_chilling',
    'reheating', 'hot_cold_holding_buffet', 'sous_vide_cook_chill_rop', 'food_preparation_thawing',
    'raw_fish_sushi_shellfish', 'dishwasher_ware_washing_temperature'];
begin
  data := p_data - 'verified' - 'supervisor' - 'limitFlag' - 'lateEntry';   -- review identity comes only from review_record
  if trim(coalesce(data ->> 'authority', '')) <> '' or trim(coalesce(data ->> 'actionOwner', '')) <> '' then
    raise exception 'authority and action owner come from the reviewer and the corrective action, not from typed text' using errcode = '22023';
  end if;
  if data ? 'captured' and data ->> 'captured' <> 'signed-out' then
    raise exception 'field captured is not valid' using errcode = '22023';
  end if;
  perform public.check_record_data(data, p_date);
  if not exists (select 1 from public.record_types t where t.code = p_type and t.active) then
    raise exception 'record type is unknown or inactive' using errcode = '22023';
  end if;
  if not exists (select 1 from public.outlets o join public.properties p on p.id = o.property_id
                 where o.id = p_outlet and o.property_id = p_property and o.active and p.active) then
    raise exception 'outlet does not belong to the property, or is inactive' using errcode = '22023';
  end if;

  select p.timezone into v_tz from public.properties p where p.id = p_property;
  v_now := private.local_horizon(now(), v_tz);
  if p_date > v_now::date then raise exception 'record date cannot be in the future' using errcode = '22023'; end if;
  foreach k in array array['time', 'checkTime'] loop
    v := coalesce(data ->> k, '');
    if v <> '' and v !~ '^([01][0-9]|2[0-3]):[0-5][0-9](:[0-5][0-9])?$' then
      raise exception 'field % must be a time (HH:MM)', k using errcode = '22023';
    end if;
  end loop;
  v_time := nullif(data ->> 'time', '')::time;
  v_check := nullif(data ->> 'checkTime', '')::time;
  if v_time is not null and p_date + v_time > v_now then raise exception 'field time cannot be in the future' using errcode = '22023'; end if;
  -- a measurement earlier on the clock than the start of the record was taken after midnight
  if v_check is not null and p_date + v_check + (case when v_check < v_time then interval '1 day' else interval '0' end) > v_now then
    raise exception 'field checkTime cannot be in the future' using errcode = '22023';
  end if;
  v_prep := coalesce(data ->> 'prepared', '');
  if v_prep <> '' then
    if v_prep !~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}(T([01][0-9]|2[0-3]):[0-5][0-9](:[0-5][0-9])?)?$' then
      raise exception 'field prepared must be a date or date and time' using errcode = '22023';
    end if;
    if v_prep::timestamp > v_now then raise exception 'field prepared cannot be in the future' using errcode = '22023'; end if;
    foreach k in array array['discard', 'expiry'] loop
      v := coalesce(data ->> k, '');
      if v ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}' and left(v, 10)::date < v_prep::timestamp::date then
        raise exception 'field % cannot be before the preparation date', k using errcode = '22023';
      end if;
    end loop;
  end if;

  v_res := case data ->> 'result'
    when 'Compliant' then 'ok' when 'Compliant / مطابق' then 'ok'
    when 'Deviation' then 'dev' when 'Deviation / انحراف' then 'dev'
    when 'Observation' then 'obs' when 'Observation / ملاحظة' then 'obs' end;
  if v_res is null then raise exception 'result must be chosen: Compliant, Deviation or Observation' using errcode = '22023'; end if;

  v_has_any := exists (select 1 from public.critical_limits l where l.active and l.property_id = p_property
    and l.record_type = p_type and (l.outlet_id is null or l.outlet_id = p_outlet));
  if v_has_any and not (p_type = any (temp_types)) and trim(coalesce(data ->> 'reading', '')) = '' then
    -- Compliant without a reading is possible only for a named parameter that no limit (nor a catch-all) covers
    if v_res = 'ok' and (trim(coalesce(data ->> 'parameter', '')) = '' or exists (select 1 from public.critical_limits l
         where l.active and l.property_id = p_property and l.record_type = p_type and (l.outlet_id is null or l.outlet_id = p_outlet)
           and lower(trim(l.parameter)) in ('', lower(trim(data ->> 'parameter'))))) then
      raise exception 'an approved limit covers this check: enter the reading, or record Observation or Deviation' using errcode = '22023';
    end if;
    data := data || jsonb_build_object('limitFlag', 'no reading although an approved limit exists for this check');
  elsif p_type = any (temp_types) or v_has_any then
    v_unit := upper(replace(trim(coalesce(data ->> 'unit', '')), '°', ''));
    if v_unit not in ('C', 'F') then raise exception 'a temperature record needs unit C or F' using errcode = '22023'; end if;
    v_val := private.num(data ->> 'reading');
    if v_val is null then raise exception 'temperature reading must be a number' using errcode = '22023'; end if;
    if v_val < (case v_unit when 'C' then -100 else -148 end) or v_val > (case v_unit when 'C' then 400 else 752 end) then
      raise exception 'temperature reading is physically impossible' using errcode = '22023';
    end if;
    if p_type = 'cooling_blast_chilling' and (private.num(data ->> 'start') is null or private.num(data ->> 'end') is null) then
      raise exception 'cooling needs numeric start and final readings' using errcode = '22023';
    end if;
    select * into v_lim from public.critical_limits l
    where l.active and l.property_id = p_property and l.record_type = p_type and (l.outlet_id is null or l.outlet_id = p_outlet)
      and lower(trim(l.parameter)) in ('', lower(trim(coalesce(data ->> 'parameter', ''))))
    order by (l.parameter <> '') desc, (l.outlet_id is not null) desc, l.created_at desc limit 1;
    v_has_lim := found;
    if v_has_any and not v_has_lim then
      data := data || jsonb_build_object('limitFlag', 'parameter matches no approved limit');
    end if;
    if v_has_lim then
      if v_lim.unit <> v_unit then raise exception 'the approved limit is in °%, not °%', v_lim.unit, v_unit using errcode = '22023'; end if;
      v_out := coalesce(v_val < v_lim.min_value, false) or coalesce(v_val > v_lim.max_value, false);
      if p_type = 'cooling_blast_chilling' then
        v_out := v_out or coalesce(private.num(data ->> 'end') > v_lim.max_value, false);
      end if;
      -- the stored limit is the approved one, not what the device typed
      data := data || jsonb_build_object('limit',
        concat_ws(' ', 'min ' || v_lim.min_value, 'max ' || v_lim.max_value, '°' || v_lim.unit));
    end if;
    if v_res = 'ok' and not v_has_lim then
      raise exception 'no approved limit for this check: record Observation or ask the Food Safety Manager to set one' using errcode = '22023';
    end if;
    if v_out and v_res <> 'dev' then raise exception 'reading is outside the approved limit: result must be Deviation' using errcode = '22023'; end if;
  end if;

  deviation := v_res = 'dev';
  -- record types whose meaning depends on particular fields (no limit or percentage is implied)
  foreach k in array case p_type
      when 'traceability' then array['item', 'lot']
      when 'mock_recall' then array['item', 'lot', 'qty', 'qtyRecovered', 'start', 'end']
      when 'product_hold' then array['item', 'lot', 'disposition']
      when 'water_quality' then array['sample', 'method']
      when 'ice_quality' then array['sample', 'method']
      when 'effectiveness_verification' then array['reference', 'method']
      else array[]::text[] end loop
    if length(trim(coalesce(data ->> k, ''))) = 0 then raise exception '% needs field %', p_type, k using errcode = '22023'; end if;
  end loop;
  v_ref := trim(data ->> 'reference');
  if p_type = 'effectiveness_verification' and not exists (select 1 from public.corrective_actions c
       join public.haccp_records h on h.id = c.record_id
       where c.property_id = p_property and h.record_no = v_ref) then
    raise exception 'reference must be the record number of a record with a corrective action in this property' using errcode = '22023';
  end if;
  if deviation then
    foreach k in array array['action', 'disposition'] loop
      if length(trim(coalesce(data ->> k, ''))) = 0 then raise exception 'a deviation needs field %', k using errcode = '22023'; end if;
    end loop;
  end if;
end $$;
revoke all on function private.prepare_record(uuid, uuid, text, date, jsonb), private.num(text),
  private.local_horizon(timestamptz, text) from public, anon, authenticated, service_role;

create or replace function private.display_name(p uuid) returns text
language sql stable security definer set search_path = '' as $$
  select coalesce(nullif(trim((select full_name from public.profiles where id = p)), ''), 'user ' || left(p::text, 8), '')
$$;
revoke all on function private.display_name(uuid) from public, anon, authenticated, service_role;

-- Runs for every insert, including a direct one by the database owner.
create or replace function public.records_before_insert() returns trigger
language plpgsql security definer set search_path = '' as $$
declare v_day date := (now() at time zone 'UTC')::date; v_n integer; v_code integer; p record; v_tz_today date; v_days integer;
begin
  new.created_by := auth.uid();
  new.data := new.data || jsonb_build_object('by', private.display_name(new.created_by));
  select d.data, d.deviation into new.data, new.is_deviation
  from private.prepare_record(new.property_id, new.outlet_id, new.record_type, new.record_date, new.data) d;
  select (now() at time zone timezone)::date, backdate_days into v_tz_today, v_days
  from public.properties where id = new.property_id;
  if new.amends_id is not null then
    new.data := new.data || (select coalesce(jsonb_object_agg(e.key, e.value), '{}'::jsonb)
      from public.haccp_records o, jsonb_each(o.data) e where o.id = new.amends_id and e.key in ('lateEntry', 'captured'));
  end if;
  if new.amends_id is null and new.record_date < v_tz_today - v_days then
    if new.record_date < v_tz_today - 31 or length(trim(coalesce(new.data ->> 'lateReason', ''))) < 5 then
      raise exception 'record date is older than the % days allowed: up to 31 days needs a late-entry reason', v_days using errcode = '22023';
    end if;
    new.data := new.data || jsonb_build_object('lateEntry', (v_tz_today - new.record_date)::text || ' days late');
  end if;
  perform pg_advisory_xact_lock(7771002, hashtext(new.property_id::text));
  if coalesce(new.data ->> 'time', '') <> '' and exists (select 1 from public.haccp_records r where r.property_id = new.property_id and r.outlet_id = new.outlet_id
             and r.record_type = new.record_type and r.record_date = new.record_date and r.status <> 'voided'
             and r.data = new.data and r.id is distinct from new.amends_id) then
    raise exception 'an identical record already exists' using errcode = 'PT409';
  end if;
  insert into private.record_counters as c (property_id, day, n) values (new.property_id, v_day, 1)
  on conflict (property_id, day) do update set n = c.n + 1 returning n into v_n;
  select c.code into v_code from private.property_codes c where c.property_id = new.property_id;
  if not found then                     -- serialised by the advisory lock above
    insert into private.property_codes (property_id) values (new.property_id) returning code into v_code;
  end if;
  new.record_no := 'HACCP-' || to_char(v_day, 'YYYYMMDD') || '-P' || v_code || '-' || lpad(v_n::text, 5, '0');
  new.status := 'submitted';
  new.current_version := 1;
  new.created_at := now();
  new.voided_reason := null;
  new.superseded_by := null;
  return new;
end $$;
revoke all on function public.records_before_insert() from public, anon, authenticated, service_role;

create or replace function private.same_actor(p uuid) returns void
language plpgsql stable set search_path = '' as $$
begin
  if p is not null and p is distinct from auth.uid() then
    raise exception 'the signed-in account changed: nothing was saved' using errcode = 'PT401';
  end if;
end $$;
revoke all on function private.same_actor(uuid) from public, anon, authenticated, service_role;

create or replace function public.create_record(p_property uuid, p_outlet uuid, p_type text, p_date date, p_data jsonb,
  p_client_id uuid, p_amends uuid default null, p_actor uuid default null) returns uuid
language plpgsql security definer set search_path = '' as $$
declare v_id uuid; o public.haccp_records;
begin
  perform private.same_actor(p_actor);
  if auth.uid() is null or not public.has_role_for_outlet(p_property, p_outlet,
       array['employee', 'supervisor', 'food_safety_manager', 'admin']::public.app_role[]) then
    raise exception 'not allowed for this outlet' using errcode = '42501';
  end if;
  if p_client_id is null then raise exception 'client id is required' using errcode = '22023'; end if;
  -- a retry after a lost connection returns the record already saved
  perform pg_advisory_xact_lock(7771003, hashtext(auth.uid()::text || p_client_id::text));
  select r.id into v_id from public.haccp_records r where r.created_by = auth.uid() and r.client_id = p_client_id;
  if found then
    if exists (select 1 from public.haccp_record_versions v join public.haccp_records h on h.id = v.record_id
               where v.record_id = v_id and v.version = 1
               and ((v.data - array['by', 'limit', 'limitFlag', 'lateEntry', 'captured']) <> (p_data - array['by', 'limit', 'limitFlag', 'lateEntry', 'captured', 'verified', 'supervisor'])
                    or h.property_id <> p_property or h.outlet_id <> p_outlet or h.record_type <> p_type or h.record_date <> p_date)) then
      raise exception 'this client id was already used for different data' using errcode = 'PT409';
    end if;
    return v_id;
  end if;
  if p_amends is not null then
    select * into o from public.haccp_records where id = p_amends for update;
    if not found or o.property_id <> p_property or o.outlet_id <> p_outlet then
      raise exception 'the corrected record must belong to the same outlet' using errcode = '22023';
    end if;
    if o.status = 'voided' or o.superseded_by is not null then
      raise exception 'that record is voided or already superseded' using errcode = 'PT409';
    end if;
    if o.record_type <> p_type or o.record_date <> p_date then
      raise exception 'a correction keeps the record type and date of the original' using errcode = '22023';
    end if;
    if not (public.has_role_for_outlet(p_property, p_outlet, array['food_safety_manager']::public.app_role[])
            or (o.status <> 'approved' and o.created_by = auth.uid())) then
      raise exception 'not allowed to correct that record' using errcode = '42501';
    end if;
  end if;
  insert into public.haccp_records (record_no, property_id, outlet_id, record_type, record_date, data, created_by, amends_id, client_id)
  values ('', p_property, p_outlet, p_type, p_date, p_data, auth.uid(), p_amends, p_client_id) returning id into v_id;
  if p_amends is not null then
    perform set_config('app.workflow', 'on', true);
    update public.haccp_records set superseded_by = v_id, is_deviation = is_deviation where id = p_amends;
    if o.is_deviation then update public.haccp_records set is_deviation = true where id = v_id; end if;
    perform set_config('app.workflow', 'off', true);
  end if;
  return v_id;
end $$;

drop function public.amend_record(uuid, jsonb, text);
drop function public.review_record(uuid, public.review_decision, text);
drop function public.void_record(uuid, text);
drop function public.advance_corrective_action(uuid, public.action_status, text);

create or replace function private.chain(p uuid) returns setof uuid
language sql stable security definer set search_path = '' as $$
  with recursive c as (select id, amends_id from public.haccp_records where id = p
    union select h.id, h.amends_id from public.haccp_records h join c on h.id = c.amends_id)
  select id from c
$$;
revoke all on function private.chain(uuid) from public, anon, authenticated, service_role;

-- Locks the record and refuses a caller who has not seen its current version.
create or replace function private.lock_record(p_id uuid, p_expected integer) returns public.haccp_records
language plpgsql security definer set search_path = '' as $$
declare r public.haccp_records;
begin
  select * into r from public.haccp_records where id = p_id for update;
  if not found or not public.has_role_for_outlet(r.property_id, r.outlet_id,
       array['employee', 'supervisor', 'food_safety_manager', 'admin']::public.app_role[]) then
    raise exception 'record not found' using errcode = 'P0002';
  end if;
  if p_expected is null or r.current_version <> p_expected then
    raise exception 'record changed: you saw version %, it is now version %', p_expected, r.current_version using errcode = 'PT409';
  end if;
  return r;
end $$;
revoke all on function private.lock_record(uuid, integer) from public, anon, authenticated, service_role;

create or replace function public.amend_record(p_id uuid, p_expected_version integer, p_data jsonb, p_reason text,
  p_actor uuid default null) returns integer
language plpgsql security definer set search_path = '' as $$
declare r public.haccp_records; v_fsm boolean; v_data jsonb; v_dev boolean;
begin
  perform private.same_actor(p_actor);
  r := private.lock_record(p_id, p_expected_version);
  if r.status = 'voided' or r.superseded_by is not null then raise exception 'voided or superseded records cannot be amended' using errcode = '42501'; end if;
  if length(trim(coalesce(p_reason, ''))) < 5 then raise exception 'an amendment reason of at least 5 characters is required' using errcode = '22023'; end if;
  v_fsm := public.has_role_for_outlet(r.property_id, r.outlet_id, array['food_safety_manager']::public.app_role[]);
  if not (v_fsm or (r.status <> 'approved' and auth.uid() = r.created_by)) then
    raise exception 'not allowed to amend this record' using errcode = '42501';
  end if;
  select d.data, d.deviation into v_data, v_dev from private.prepare_record(r.property_id, r.outlet_id, r.record_type,
    r.record_date, p_data || jsonb_build_object('by', r.data ->> 'by')) d;
  if r.data ? 'lateEntry' then v_data := v_data || jsonb_build_object('lateEntry', r.data ->> 'lateEntry'); end if;
  if r.data ? 'captured' then v_data := v_data || jsonb_build_object('captured', r.data ->> 'captured'); end if;
  perform set_config('app.workflow', 'on', true);
  -- once a deviation, always reviewed as a deviation
  update public.haccp_records set data = v_data, current_version = r.current_version + 1, status = 'submitted',
    is_deviation = r.is_deviation or v_dev where id = p_id;
  perform set_config('app.workflow', 'off', true);
  perform public.append_version(p_id, r.current_version + 1, v_data, auth.uid(), trim(p_reason));
  return r.current_version + 1;
end $$;

create or replace function public.review_record(p_id uuid, p_expected_version integer, p_decision public.review_decision,
  p_comment text default '', p_actor uuid default null) returns void
language plpgsql security definer set search_path = '' as $$
declare r public.haccp_records;
begin
  perform private.same_actor(p_actor);
  if not public.aal2() then raise exception 'review requires multi-factor sign-in' using errcode = '42501'; end if;
  r := private.lock_record(p_id, p_expected_version);
  if not public.has_role_for_outlet(r.property_id, r.outlet_id, array['supervisor', 'food_safety_manager']::public.app_role[]) then
    raise exception 'only a supervisor or Food Safety Manager of this outlet can review' using errcode = '42501';
  end if;
  if r.status <> 'submitted' or r.superseded_by is not null then
    raise exception 'only current submitted records can be reviewed' using errcode = 'PT409';
  end if;
  if exists (select 1 from public.haccp_record_versions v where v.record_id in (select private.chain(p_id)) and v.changed_by = auth.uid())
     or exists (select 1 from public.haccp_records h where h.id in (select private.chain(p_id)) and h.created_by = auth.uid()) then
    raise exception 'you cannot review a record you created or edited' using errcode = '42501';
  end if;
  if exists (select 1 from public.haccp_records h where h.id in (select private.chain(p_id)) and h.data ? 'lateEntry')
     and not public.has_role_for_outlet(r.property_id, r.outlet_id, array['food_safety_manager']::public.app_role[]) then
    raise exception 'a late entry must be reviewed by a Food Safety Manager' using errcode = '42501';
  end if;
  -- a flag on any earlier version or replaced record still needs the manager, even if the values were changed since
  if exists (select 1 from public.haccp_record_versions v where v.record_id in (select private.chain(p_id)) and v.data ? 'limitFlag')
     and not public.has_role_for_outlet(r.property_id, r.outlet_id, array['food_safety_manager']::public.app_role[]) then
    raise exception 'a check that no approved limit covers must be reviewed by a Food Safety Manager' using errcode = '42501';
  end if;
  if r.is_deviation then
    if not public.has_role_for_outlet(r.property_id, r.outlet_id, array['food_safety_manager']::public.app_role[]) then
      raise exception 'a deviation must be reviewed by a Food Safety Manager' using errcode = '42501';
    end if;
    if p_decision = 'approved' and not exists (select 1 from public.corrective_actions c
         where c.record_id in (select private.chain(p_id)) and c.status <> 'open') then
      raise exception 'a deviation needs a corrective action that has at least been started' using errcode = '22023';
    end if;
  end if;
  insert into public.record_reviews (record_id, version, decision, reviewer, comment)
  values (p_id, r.current_version, p_decision, auth.uid(), coalesce(p_comment, ''));
  perform set_config('app.workflow', 'on', true);
  update public.haccp_records set status = p_decision::text::public.record_status where id = p_id;
  perform set_config('app.workflow', 'off', true);
end $$;

create or replace function public.void_record(p_id uuid, p_expected_version integer, p_reason text,
  p_actor uuid default null) returns void
language plpgsql security definer set search_path = '' as $$
declare r public.haccp_records;
begin
  perform private.same_actor(p_actor);
  r := private.lock_record(p_id, p_expected_version);
  if not public.has_role_for_outlet(r.property_id, r.outlet_id, array['food_safety_manager']::public.app_role[]) then
    raise exception 'only a Food Safety Manager of this outlet can void' using errcode = '42501';
  end if;
  if r.status = 'voided' then raise exception 'record already voided' using errcode = 'PT409'; end if;
  if r.superseded_by is not null then raise exception 'void the latest correction of this record first' using errcode = 'PT409'; end if;
  if length(trim(coalesce(p_reason, ''))) < 5 then raise exception 'a void reason of at least 5 characters is required' using errcode = '22023'; end if;
  if r.is_deviation and exists (select 1 from public.haccp_record_versions v
       where v.record_id in (select private.chain(p_id)) and v.changed_by = auth.uid()) then
    raise exception 'another Food Safety Manager must void a deviation you recorded' using errcode = '42501';
  end if;
  perform set_config('app.workflow', 'on', true);
  update public.haccp_records set status = 'voided', voided_reason = trim(p_reason) where id = p_id;
  -- the original becomes current again, so it is never stranded behind a voided replacement
  update public.haccp_records set superseded_by = null where superseded_by = p_id;
  perform set_config('app.workflow', 'off', true);
end $$;

create or replace function public.create_corrective_action(p_record uuid, p_description text, p_owner uuid, p_due timestamptz,
  p_actor uuid default null) returns uuid
language plpgsql security definer set search_path = '' as $$
declare r public.haccp_records; v_id uuid;
begin
  perform private.same_actor(p_actor);
  select * into r from public.haccp_records where id = p_record for update;
  if not found or not public.has_role_for_outlet(r.property_id, r.outlet_id, array['supervisor', 'food_safety_manager']::public.app_role[]) then
    raise exception 'not allowed' using errcode = '42501';
  end if;
  if r.status = 'voided' then raise exception 'no corrective action on a voided record' using errcode = 'PT409'; end if;
  if p_due is null or p_due < now() then raise exception 'due date must be in the future' using errcode = '22023'; end if;
  insert into public.corrective_actions (record_id, property_id, description, owner_user, due_at, created_by)
  values (p_record, r.property_id, trim(p_description), p_owner, p_due, auth.uid()) returning id into v_id;
  return v_id;
end $$;

-- Nothing about verification or closure can be supplied when the action is created.
create or replace function public.ca_clear_on_insert() returns trigger
language plpgsql set search_path = '' as $$
begin
  new.effectiveness_check := ''; new.root_cause := ''; new.status := 'open';
  new.verified_by := null; new.closed_by := null; new.closed_at := null;
  return new;
end $$;
revoke all on function public.ca_clear_on_insert() from public, anon, authenticated, service_role;
create trigger ca_clear_trg before insert on public.corrective_actions for each row execute function public.ca_clear_on_insert();
create trigger ca_no_truncate before truncate on public.corrective_actions for each statement execute function public.forbid_change();

-- open -> in_progress (root cause) -> verified (effectiveness) -> closed; verified -> in_progress when not effective.
create or replace function public.advance_corrective_action(p_id uuid, p_expected public.action_status,
  p_to public.action_status, p_note text, p_actor uuid default null) returns void
language plpgsql security definer set search_path = '' as $$
declare c public.corrective_actions; v_outlet uuid; v_sup boolean; v_fsm boolean; v_note text := trim(coalesce(p_note, ''));
begin
  perform private.same_actor(p_actor);
  select * into c from public.corrective_actions where id = p_id for update;
  if not found then raise exception 'corrective action not found' using errcode = 'P0002'; end if;
  select outlet_id into v_outlet from public.haccp_records where id = c.record_id and property_id = c.property_id;
  if not found then raise exception 'source record not found' using errcode = '22023'; end if;
  if not public.has_role_for_outlet(c.property_id, v_outlet, array['employee', 'supervisor', 'food_safety_manager', 'admin']::public.app_role[]) then
    raise exception 'not allowed' using errcode = '42501';
  end if;
  v_sup := public.has_role_for_outlet(c.property_id, v_outlet, array['supervisor', 'food_safety_manager']::public.app_role[]);
  v_fsm := public.has_role_for_outlet(c.property_id, v_outlet, array['food_safety_manager']::public.app_role[]);
  if c.status is distinct from p_expected then raise exception 'corrective action changed: it is now %', c.status using errcode = 'PT409'; end if;
  if length(v_note) < 5 then raise exception 'a note of at least 5 characters is required' using errcode = '22023'; end if;
  perform set_config('app.workflow', 'on', true);
  if c.status = 'open' and p_to = 'in_progress' then
    if not (auth.uid() = c.owner_user or v_sup) then raise exception 'not allowed' using errcode = '42501'; end if;
    update public.corrective_actions set status = p_to, root_cause = v_note where id = p_id;
  elsif c.status = 'in_progress' and p_to = 'verified' then
    if not (v_sup and public.aal2()) or auth.uid() = c.owner_user or auth.uid() = c.created_by then
      raise exception 'verification needs a supervisor or manager with multi-factor sign-in who neither owns nor opened the action' using errcode = '42501';
    end if;
    update public.corrective_actions set status = p_to, verified_by = auth.uid(), effectiveness_check = v_note where id = p_id;
  elsif c.status = 'verified' and p_to = 'in_progress' then
    if not v_fsm then raise exception 'only a Food Safety Manager can reopen' using errcode = '42501'; end if;
    update public.corrective_actions set status = p_to, verified_by = null, effectiveness_check = '' where id = p_id;
  elsif c.status = 'verified' and p_to = 'closed' then
    if not v_fsm or auth.uid() = c.owner_user or auth.uid() = c.verified_by or auth.uid() = c.created_by then
      raise exception 'closure needs a Food Safety Manager who neither owns, opened nor verified the action' using errcode = '42501';
    end if;
    update public.corrective_actions set status = p_to, closed_by = auth.uid(), closed_at = now() where id = p_id;
  else
    raise exception 'transition % -> % is not allowed', c.status, p_to using errcode = '22023';
  end if;
  perform set_config('app.workflow', 'off', true);
end $$;

create or replace function public.set_critical_limit(p_property uuid, p_outlet uuid, p_type text, p_parameter text,
  p_unit text, p_min numeric, p_max numeric, p_source text, p_actor uuid default null) returns uuid
language plpgsql security definer set search_path = '' as $$
declare v_id uuid;
begin
  perform private.same_actor(p_actor);
  if not public.has_role_for_outlet(p_property, p_outlet, array['food_safety_manager']::public.app_role[]) then
    raise exception 'only a Food Safety Manager (with multi-factor sign-in) can approve limits' using errcode = '42501';
  end if;
  perform pg_advisory_xact_lock(7771004, hashtext(p_property::text));
  update public.critical_limits set active = false where active and property_id = p_property and record_type = p_type
    and outlet_id is not distinct from p_outlet and lower(trim(parameter)) = lower(trim(coalesce(p_parameter, '')));
  insert into public.critical_limits (property_id, outlet_id, record_type, parameter, unit, min_value, max_value, source, approved_by)
  values (p_property, p_outlet, p_type, trim(coalesce(p_parameter, '')), p_unit, p_min, p_max, trim(coalesce(p_source, '')), auth.uid())
  returning id into v_id;
  return v_id;
end $$;

-- ---------------------------------------------------------------- master-data guards (L1, L5, M4)
create or replace function public.master_guard() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if tg_table_name = 'properties' then
    if not exists (select 1 from pg_catalog.pg_timezone_names z where z.name = new.timezone) then
      raise exception 'unknown time zone' using errcode = '22023';
    end if;
  elsif tg_table_name = 'outlets' then
    if new.property_id <> old.property_id then raise exception 'an outlet cannot move to another property' using errcode = '42501'; end if;
  elsif tg_table_name = 'memberships' then
    if tg_op = 'UPDATE' and (new.user_id <> old.user_id or new.property_id <> old.property_id) then
      raise exception 'a membership cannot be moved' using errcode = '42501';
    end if;
    if auth.uid() is not null and not public.is_owner() then
      if new.role in ('food_safety_manager', 'admin') or (tg_op = 'UPDATE' and old.role in ('food_safety_manager', 'admin')) then
        raise exception 'only the owner manages Food Safety Manager and administrator roles' using errcode = '42501';
      end if;
      if tg_op = 'INSERT' and exists (select 1 from public.memberships m where m.user_id = new.user_id and m.property_id <> new.property_id) then
        raise exception 'that account belongs to another property; ask the owner' using errcode = '42501';
      end if;
    end if;
  end if;
  return new;
end $$;
revoke all on function public.master_guard() from public, anon, authenticated, service_role;
create trigger properties_guard_trg before insert or update on public.properties for each row execute function public.master_guard();
create trigger outlets_guard_trg before update on public.outlets for each row execute function public.master_guard();
create trigger memberships_roles_guard_trg before insert or update on public.memberships for each row execute function public.master_guard();

-- The name shown on records is set by the owner or an administrator, never by the person themselves.
create or replace function public.profile_name_guard() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is not null and new.full_name is distinct from old.full_name and new.id = auth.uid() and not public.is_owner() then
    raise exception 'your display name is managed by the owner or an administrator' using errcode = '42501';
  end if;
  return new;
end $$;
revoke all on function public.profile_name_guard() from public, anon, authenticated, service_role;
create trigger profiles_name_guard_trg before update on public.profiles for each row execute function public.profile_name_guard();

-- API callers cannot choose timestamps (H16).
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
    if tg_table_name = 'site_settings' then new.updated_by := auth.uid(); else new.edited_by := auth.uid(); end if;
  end if;
  return new;
end $$;
revoke all on function public.server_created_at(), public.server_updated_at() from public, anon, authenticated, service_role;
do $$
declare t text;
begin
  foreach t in array array['properties', 'outlets', 'profiles', 'memberships'] loop
    execute format('create trigger %I before insert or update on public.%I for each row execute function public.server_created_at()', t || '_server_time', t);
  end loop;
  foreach t in array array['site_settings', 'content_drafts'] loop
    execute format('create trigger %I before insert or update on public.%I for each row execute function public.server_updated_at()', t || '_server_time', t);
  end loop;
end $$;

-- ---------------------------------------------------------------- privileges (M2, L9, L10)
-- Writes happen only through the functions above.
revoke insert, update, delete, truncate, references, trigger on public.haccp_records, public.corrective_actions,
  public.haccp_record_versions, public.record_reviews, public.audit_log from anon, authenticated, service_role;
revoke truncate, references, trigger on public.properties, public.outlets, public.profiles, public.memberships,
  public.record_types, public.site_settings, public.content_drafts from anon, authenticated, service_role;
revoke all on public.v_record_day_summary, public.v_corrective_actions_status from anon, authenticated, service_role;
grant select on public.v_record_day_summary, public.v_corrective_actions_status to authenticated, service_role;
revoke all on sequence public.record_no_seq, public.audit_log_id_seq, public.haccp_record_versions_id_seq,
  public.record_reviews_id_seq from anon, authenticated, service_role;
revoke execute on function public.append_version(uuid, integer, jsonb, uuid, text), public.next_record_no(),
  public.check_record_data(jsonb, date), public.records_after_insert(), public.ca_before_insert(), public.handle_new_user(),
  public.forbid_change(), public.require_workflow(), public.profiles_guard(), public.memberships_guard(),
  public._can_see_property_admin(uuid), public.shares_property(uuid)
  from public, anon, authenticated, service_role;
do $$
declare t text;
begin
  foreach t in array array['properties', 'outlets', 'profiles', 'memberships', 'record_types', 'haccp_records',
    'haccp_record_versions', 'record_reviews', 'corrective_actions', 'site_settings', 'content_drafts', 'audit_log', 'critical_limits'] loop
    execute format('alter table public.%I force row level security', t);
  end loop;
end $$;

revoke all on function public.create_record(uuid, uuid, text, date, jsonb, uuid, uuid, uuid),
  public.amend_record(uuid, integer, jsonb, text, uuid), public.review_record(uuid, integer, public.review_decision, text, uuid),
  public.void_record(uuid, integer, text, uuid), public.create_corrective_action(uuid, text, uuid, timestamptz, uuid),
  public.advance_corrective_action(uuid, public.action_status, public.action_status, text, uuid),
  public.set_critical_limit(uuid, uuid, text, text, text, numeric, numeric, text, uuid)
  from public, anon, authenticated, service_role;
grant execute on function public.create_record(uuid, uuid, text, date, jsonb, uuid, uuid, uuid),
  public.amend_record(uuid, integer, jsonb, text, uuid), public.review_record(uuid, integer, public.review_decision, text, uuid),
  public.void_record(uuid, integer, text, uuid), public.create_corrective_action(uuid, text, uuid, timestamptz, uuid),
  public.advance_corrective_action(uuid, public.action_status, public.action_status, text, uuid),
  public.set_critical_limit(uuid, uuid, text, text, text, numeric, numeric, text, uuid)
  to authenticated;
commit;
