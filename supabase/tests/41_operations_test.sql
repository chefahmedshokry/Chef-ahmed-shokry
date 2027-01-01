-- Auditor, MFA policy, reviewer role, new record types. Run after all migrations. Test database only.
\set ON_ERROR_STOP on
\set U_O '00000000-0000-0000-0000-0000000000b0'
\set U_F '00000000-0000-0000-0000-0000000000b2'
\set U_S '00000000-0000-0000-0000-0000000000b3'
\set U_E '00000000-0000-0000-0000-0000000000b4'
\set U_A '00000000-0000-0000-0000-0000000000b5'
insert into auth.users (id) values (:'U_O'), (:'U_F'), (:'U_S'), (:'U_E'), (:'U_A');
insert into public.admin_roles values (:'U_O', 'owner');
insert into public.properties (id, name, country_code) values ('10000000-0000-0000-0000-0000000000b1', 'Ops hotel', 'EG');
insert into public.outlets (id, property_id, name) values ('20000000-0000-0000-0000-0000000000b1', '10000000-0000-0000-0000-0000000000b1', 'Kitchen');
select set_config('request.jwt.claims', '{"sub":"00000000-0000-0000-0000-0000000000b0","role":"authenticated","aal":"aal2"}', false) \g /dev/null
update public.profiles set active = true where id in (:'U_O', :'U_F', :'U_S', :'U_E', :'U_A');
insert into public.memberships (user_id, property_id, role) values
  (:'U_F', '10000000-0000-0000-0000-0000000000b1', 'food_safety_manager'), (:'U_S', '10000000-0000-0000-0000-0000000000b1', 'supervisor'),
  (:'U_E', '10000000-0000-0000-0000-0000000000b1', 'employee'), (:'U_A', '10000000-0000-0000-0000-0000000000b1', 'auditor');
select set_config('request.jwt.claims', '', false) \g /dev/null

create temp table t (k text primary key, v text);
grant all on t to authenticated;
create function pg_temp.login(u text, aal text default 'aal2') returns void language sql as $f$
  select set_config('request.jwt.claims', json_build_object('sub', '00000000-0000-0000-0000-0000000000' || u, 'role', 'authenticated', 'aal', aal)::text, false) $f$;
create function pg_temp.entry(p_type text, extra jsonb default '{}') returns uuid language sql as $f$
  select public.create_record('10000000-0000-0000-0000-0000000000b1', '20000000-0000-0000-0000-0000000000b1', p_type, current_date - 1,
    jsonb_build_object('date', (current_date - 1)::text, 'station', 'Hot', 'result', 'Observation') || extra, gen_random_uuid()) $f$;
create function pg_temp.refused(q text, pattern text, name text) returns void language plpgsql as $f$
begin
  begin execute q; exception when others then
    if sqlerrm like '%' || pattern || '%' then raise notice 'PASS: %', name; return; end if;
    raise exception 'FAIL: % (other error: %)', name, sqlerrm;
  end;
  raise exception 'FAIL: % (accepted)', name;
end $f$;
create function pg_temp.ok(cond boolean, name text) returns void language plpgsql as $f$
begin if cond then raise notice 'PASS: %', name; else raise exception 'FAIL: %', name; end if; end $f$;

set role authenticated;
select pg_temp.login('b4') \g /dev/null
insert into t values ('r', pg_temp.entry('traceability', '{"item":"salmon","lot":"L-77"}'));
select pg_temp.entry('water_quality', '{"sample":"tap","method":"lab"}') \g /dev/null
select pg_temp.entry('ice_quality', '{"sample":"ice machine","method":"lab"}') \g /dev/null
select pg_temp.entry('product_hold', '{"item":"salmon","lot":"l-77","disposition":"Held"}') \g /dev/null
select pg_temp.refused($$select pg_temp.entry('mock_recall', '{"item":"salmon","lot":"L-77","qty":"10"}')$$, 'needs field qtyRecovered', 'a mock recall without the recovered quantity is refused');
select pg_temp.entry('mock_recall', '{"item":"salmon","lot":"L-77","qty":"10","qtyRecovered":"9","start":"10:00","end":"11:00"}') \g /dev/null
select pg_temp.refused($$select * from public.trace_lot('10000000-0000-0000-0000-0000000000b1', 'L-77')$$, 'property-wide', 'a role that cannot read the whole property cannot trace');
select pg_temp.login('b3') \g /dev/null
select pg_temp.ok((select count(*) from public.trace_lot('10000000-0000-0000-0000-0000000000b1', 'L-77')) = 3, 'a lot is traced across record types regardless of letter case');
select pg_temp.login('b4') \g /dev/null
select pg_temp.refused($$select pg_temp.entry('effectiveness_verification', '{"reference":"HACCP-none","method":"recheck"}')$$, 'corrective action', 'effectiveness verification must reference a real corrective action');
select pg_temp.refused($$select pg_temp.entry('other', '{"authority":"Chef Somebody"}')$$, 'not from typed text', 'a typed authority is refused');
select pg_temp.refused($$select pg_temp.entry('other', '{"captured":"by magic"}')$$, 'captured is not valid', 'the capture marker accepts one value only');

select pg_temp.login('b3') \g /dev/null
select public.review_record((select v from t where k = 'r')::uuid, 1, 'approved', '') \g /dev/null
select pg_temp.ok((select reviewer_role from public.record_reviews where record_id = (select v from t where k = 'r')::uuid) = 'supervisor', 'the review stores the validated role of the reviewer');

select pg_temp.login('b5', 'aal1') \g /dev/null
select pg_temp.ok((select count(*) from public.haccp_records) = 0, 'an auditor without MFA sees nothing');
select pg_temp.login('b5') \g /dev/null
select pg_temp.ok((select count(*) from public.haccp_records) = 5 and (select count(*) from public.haccp_record_versions) = 5
  and (select count(*) from public.record_reviews) = 1 and (select count(*) from public.audit_log) > 0, 'an auditor with MFA reads records, versions, reviews and the audit log');
select pg_temp.ok((select count(*) from public.audit_log where property_id is distinct from '10000000-0000-0000-0000-0000000000b1') = 0, 'an auditor sees only the audit rows of their property');
select pg_temp.refused($$select pg_temp.entry('other')$$, 'not allowed', 'an auditor cannot record');
select pg_temp.refused($$select public.void_record((select v from t where k = 'r')::uuid, 1, 'auditor void')$$, 'record not found', 'an auditor cannot void');
select pg_temp.refused($$select public.set_critical_limit('10000000-0000-0000-0000-0000000000b1', null, 'reheating', '', 'C', 1, null, 'auditor source')$$, 'only a Food Safety Manager', 'an auditor cannot set limits');
reset role;

select pg_temp.login('b0') \g /dev/null
select pg_temp.refused($$insert into public.memberships (user_id, property_id, role) values ('00000000-0000-0000-0000-0000000000b5', '10000000-0000-0000-0000-0000000000b1', 'employee')$$, 'cannot also hold', 'an auditor cannot be given an operating role');
update public.properties set require_mfa_for_entry = true where id = '10000000-0000-0000-0000-0000000000b1';
set role authenticated;
select pg_temp.login('b4', 'aal1') \g /dev/null
select pg_temp.refused($$select pg_temp.entry('other')$$, 'requires multi-factor', 'a property can require MFA for entry');
select pg_temp.login('b4', 'aal2') \g /dev/null
select pg_temp.ok(pg_temp.entry('other') is not null, 'and accepts the same entry with MFA');
-- review round 3
set role authenticated;
select pg_temp.login('b4') \g /dev/null
select pg_temp.refused($$select public.create_record('10000000-0000-0000-0000-0000000000b1', '20000000-0000-0000-0000-0000000000b1', 'other', current_date - 1,
  jsonb_build_object('date', (current_date - 1)::text, 'station', 'Hot', 'result', 'Observation'), gen_random_uuid(), null, '00000000-0000-0000-0000-0000000000b3')$$,
  'account changed', 'a record meant for another account is refused');
select pg_temp.refused($$update public.profiles set full_name = 'Someone Else' where id = '00000000-0000-0000-0000-0000000000b4'$$, '', 'a user cannot rename themselves');
create function pg_temp.late(days int, reason text) returns uuid language sql as $f$
  select public.create_record('10000000-0000-0000-0000-0000000000b1', '20000000-0000-0000-0000-0000000000b1', 'other', current_date - days,
    jsonb_build_object('date', (current_date - days)::text, 'station', 'Hot', 'result', 'Observation', 'lateReason', reason, 'lateEntry', 'spoof'), gen_random_uuid()) $f$;
select pg_temp.refused($$select pg_temp.late(12, '')$$, 'late-entry reason', 'an old record without a reason is refused');
select pg_temp.refused($$select pg_temp.late(40, 'network was down')$$, 'late-entry reason', 'nothing older than 31 days is accepted');
insert into t values ('late', pg_temp.late(12, 'network was down'));
select pg_temp.ok((select data ->> 'lateEntry' like '% days late' from public.haccp_records where id = (select v from t where k = 'late')::uuid), 'a late entry is marked by the server');
select pg_temp.login('b3') \g /dev/null
select pg_temp.refused($$select public.review_record((select v from t where k = 'late')::uuid, 1, 'approved', '')$$, 'late entry', 'a supervisor cannot approve a late entry');
select pg_temp.login('b4') \g /dev/null
insert into t values ('fixed', public.create_record('10000000-0000-0000-0000-0000000000b1', '20000000-0000-0000-0000-0000000000b1', 'other', current_date - 12,
  jsonb_build_object('date', (current_date - 12)::text, 'station', 'Hot', 'result', 'Observation'), gen_random_uuid(), (select v from t where k = 'late')::uuid));
select pg_temp.ok((select data ? 'lateEntry' from public.haccp_records where id = (select v from t where k = 'fixed')::uuid), 'a replacement of a late entry stays marked late');
select pg_temp.login('b3') \g /dev/null
select pg_temp.refused($$select public.review_record((select v from t where k = 'fixed')::uuid, 1, 'approved', '')$$, 'late entry', 'and a supervisor cannot approve the replacement either');
select pg_temp.refused($$select public.set_critical_limit('10000000-0000-0000-0000-0000000000b1', null, 'reheating', '', 'C', 1, null, 'stale tab', '00000000-0000-0000-0000-0000000000b2')$$, 'account changed', 'a limit typed by another account is refused');
select pg_temp.login('b2') \g /dev/null
select public.set_critical_limit('10000000-0000-0000-0000-0000000000b1', null, 'reheating', 'soup', 'C', 1, null, 'test fixture only') \g /dev/null
select pg_temp.login('b4') \g /dev/null
insert into t values ('flag', pg_temp.entry('reheating', '{"parameter":"sauce","reading":"40","unit":"C"}'));
select public.amend_record((select v from t where k = 'flag')::uuid, 1, jsonb_build_object('date', (current_date - 1)::text, 'station', 'Hot', 'result', 'Observation', 'parameter', 'soup', 'reading', '80', 'unit', 'C'), 'changed the check') \g /dev/null
select pg_temp.login('b3') \g /dev/null
select pg_temp.refused($$select public.review_record((select v from t where k = 'flag')::uuid, 2, 'approved', '')$$, 'Food Safety Manager', 'amending away a limit flag does not avoid the manager review');

reset role;
select set_config('request.jwt.claims', '', false) \g /dev/null
select pg_temp.ok((select count(*) from public.verify_integrity()) = 0, 'history verifies after the operations tests');
