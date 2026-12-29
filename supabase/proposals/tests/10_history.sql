-- TEST ONLY. Writes one record, one amendment and a review through the normal API paths.
-- psql variable "n" (1 or 2) keeps the two runs apart.
\set ON_ERROR_STOP on
create schema if not exists t;
create table if not exists t.ctx (k text primary key, v text);
grant usage on schema t to authenticated, anon, service_role;
grant all on t.ctx to authenticated;
select set_config('t.n', :'n', false) \g /dev/null
do $$
declare
  n text := current_setting('t.n');
  O uuid := '00000000-0000-0000-0000-0000000000a0';
  E uuid := '00000000-0000-0000-0000-0000000000a4';
  P uuid; OUT1 uuid; r uuid; r2 uuid;
  d date := (now() at time zone 'Africa/Cairo')::date - 1;
begin
  insert into auth.users (id) values (O), (E) on conflict do nothing;
  insert into public.admin_roles values (O, 'owner') on conflict do nothing;
  -- account activation needs the owner's claims, as in the SQL editor session of a signed-in owner
  perform set_config('request.jwt.claims', json_build_object('sub', O, 'role', 'authenticated', 'aal', 'aal2')::text, true);
  update public.profiles set active = true where id in (O, E);
  insert into public.properties (name, country_code) values ('Hotel ' || n, 'EG') returning id into P;
  insert into public.outlets (property_id, name) values (P, 'Kitchen') returning id into OUT1;
  insert into public.memberships (user_id, property_id, role) values (E, P, 'employee');
  perform set_config('request.jwt.claims', json_build_object('sub', E, 'role', 'authenticated', 'aal', 'aal1')::text, true);
  set local role authenticated;
  insert into public.haccp_records (property_id, outlet_id, record_type, record_date, data)
  values (P, OUT1, (select code from public.record_types order by code limit 1), d,
          jsonb_build_object('date', d::text, 'station', 'Hot', 'by', 'E')) returning id into r;
  perform public.amend_record(r, jsonb_build_object('date', d::text, 'station', 'Cold', 'by', 'E'), 'station corrected');
  reset role;
  -- a value in an older format, stored before any time rule existed
  insert into public.haccp_records (property_id, outlet_id, record_type, record_date, data)
  select P, OUT1, (select code from public.record_types order by code limit 1), d,
         jsonb_build_object('date', d::text, 'station', 'Hot', 'by', 'E', 'time', '7:30')
  where set_config('request.jwt.claims', json_build_object('sub', E, 'role', 'authenticated', 'aal', 'aal1')::text, true) is not null
  returning id into r2;
  insert into t.ctx values ('legacy_time' || n, r2::text);
  insert into t.ctx values ('record' || n, r::text), ('property' || n, P::text), ('outlet' || n, OUT1::text);
end $$;
