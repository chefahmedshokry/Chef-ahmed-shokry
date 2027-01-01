-- Auditor role, MFA policy, reviewer role evidence, traceability / recall / hold / water / ice / effectiveness types.
-- Local validation only.
begin;
set local lock_timeout = '10s';

-- ---------------------------------------------------------------- record fields
create or replace function public.check_record_data(p_data jsonb, p_date date) returns void
language plpgsql immutable set search_path = '' as $$
declare
  allowed text[] := array['type','date','time','outlet','station','shift','service','area','item','supplier','lot','origin',
    'equipment','ccp','method','sample','reading','unit','limit','result','disposition','by','verified','supervisor',
    'parameter','checkTime','start','end','instrument','calDue','qty','hold','authority','actionOwner','actionDue',
    'effectiveness','chemical','concentration','contact','recipe','allergen','ticket','delivery','expiry','prepared',
    'discard','transport','lab','action','root','prevent','follow','evidence','notes',
    'qtyRecovered','reference','captured','limitFlag','lateReason','lateEntry'];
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

-- The combined water/ice and traceability/recall types stay for existing history and queued entries.
insert into public.record_types (code, label_en, label_ar) values
  ('water_quality', 'Water quality', 'جودة المياه'),
  ('ice_quality', 'Ice quality', 'جودة الثلج'),
  ('traceability', 'Product traceability', 'تتبع المنتج'),
  ('mock_recall', 'Mock recall exercise', 'تمرين الاستدعاء التجريبي'),
  ('product_hold', 'Product hold / release', 'حجز المنتج والإفراج عنه'),
  ('effectiveness_verification', 'Effectiveness verification', 'التحقق من فاعلية الإجراء')
on conflict (code) do nothing;

-- Every record of the property that names a lot. Only roles that read the whole property may trace, so that a
-- partial answer is never shown as "no record". Row security still applies to the caller.
create or replace function public.trace_lot(p_property uuid, p_lot text) returns setof public.haccp_records
language plpgsql stable security invoker set search_path = '' as $$
begin
  if not (public.is_owner() or public.has_role(p_property, array['supervisor', 'food_safety_manager', 'auditor']::public.app_role[])) then
    raise exception 'tracing needs a property-wide supervisor, Food Safety Manager or auditor' using errcode = '42501';
  end if;
  return query select r.* from public.haccp_records r
    where r.property_id = p_property and length(trim(p_lot)) > 0
      and lower(trim(r.data ->> 'lot')) = lower(trim(p_lot))
    order by r.record_date, r.created_at;
end $$;
revoke all on function public.trace_lot(uuid, text) from public, anon, authenticated, service_role;
grant execute on function public.trace_lot(uuid, text) to authenticated;

-- ---------------------------------------------------------------- reviewer identity and role (H5, M5)
alter table public.record_reviews add column reviewer_role text;
create or replace function public.review_role() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  select m.role::text into new.reviewer_role
  from public.memberships m join public.haccp_records r on r.id = new.record_id
  where m.user_id = new.reviewer and m.active and m.property_id = r.property_id
    and (m.outlet_id is null or m.outlet_id = r.outlet_id) and m.role in ('supervisor', 'food_safety_manager')
  order by (m.role = 'food_safety_manager') desc limit 1;
  if new.reviewer_role is null then raise exception 'reviewer holds no reviewing role for this outlet' using errcode = '42501'; end if;
  return new;
end $$;
revoke all on function public.review_role() from public, anon, authenticated, service_role;
create trigger record_reviews_role_trg before insert on public.record_reviews for each row execute function public.review_role();

-- ---------------------------------------------------------------- MFA for entry is a per-property decision
alter table public.properties add column require_mfa_for_entry boolean not null default false;
create or replace function public.entry_mfa_guard() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is not null and not public.aal2()
     and (select p.require_mfa_for_entry from public.properties p where p.id = new.property_id) then
    raise exception 'this property requires multi-factor sign-in to record' using errcode = '42501';
  end if;
  return new;
end $$;
revoke all on function public.entry_mfa_guard() from public, anon, authenticated, service_role;
create trigger records_entry_mfa_trg before insert or update of data on public.haccp_records
  for each row execute function public.entry_mfa_guard();

-- ---------------------------------------------------------------- auditor: reads one property, writes nothing
-- has_role() already demands aal2 for every role except employee and supervisor.
create or replace function public.auditor_guard() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if new.role = 'auditor' or (tg_op = 'UPDATE' and old.role = 'auditor') then
    if auth.uid() is not null and not public.is_owner() then
      raise exception 'only the owner manages auditors' using errcode = '42501';
    end if;
  end if;
  if new.active then
    perform pg_advisory_xact_lock(7771005, hashtext(new.user_id::text));
    if new.role = 'auditor' and new.outlet_id is not null then
      raise exception 'an auditor is assigned to a whole property' using errcode = '22023';
    end if;
    if exists (select 1 from public.memberships m where m.user_id = new.user_id and m.property_id = new.property_id
               and m.active and m.id <> new.id and (m.role = 'auditor') <> (new.role = 'auditor')) then
      raise exception 'an auditor cannot also hold an operating role in the same property' using errcode = '42501';
    end if;
  end if;
  return new;
end $$;
revoke all on function public.auditor_guard() from public, anon, authenticated, service_role;
create trigger memberships_auditor_guard_trg before insert or update on public.memberships
  for each row execute function public.auditor_guard();

create policy records_auditor_read on public.haccp_records for select to authenticated
  using (public.has_role(property_id, array['auditor']::public.app_role[]));
create policy ca_auditor_read on public.corrective_actions for select to authenticated
  using (public.has_role(property_id, array['auditor']::public.app_role[]));
create policy outlets_auditor_read on public.outlets for select to authenticated
  using (public.has_role(property_id, array['auditor']::public.app_role[]));
create policy memberships_auditor_read on public.memberships for select to authenticated
  using (public.has_role(property_id, array['auditor']::public.app_role[]));
create policy audit_auditor_read on public.audit_log for select to authenticated
  using (property_id is not null and public.has_role(property_id, array['auditor']::public.app_role[]));
commit;
