-- Tests for migrations 20261230*. Real SQL against a disposable PostgreSQL; no mocks.
\set ON_ERROR_STOP on
create schema if not exists t4;
grant usage on schema t4 to authenticated, anon;
create table t4.ids (k text primary key, v uuid);
grant select, insert, update on t4.ids to authenticated;
create function t4.ok(cond boolean, name text) returns void language plpgsql as $$
begin if cond is not true then raise exception 'FAIL: %', name; end if; raise notice 'PASS: %', name; end $$;
-- passes only when the statement is rejected with exactly this SQLSTATE
create function t4.fails(stmt text, state text, name text) returns void language plpgsql as $$
declare got text := null; msg text;
begin
  begin execute stmt; exception when others then got := sqlstate; msg := sqlerrm; end;
  if got is distinct from state then raise exception 'FAIL: % (got % %, wanted %)', name, coalesce(got, 'success'), msg, state; end if;
  raise notice 'PASS: %', name;
end $$;
create function t4.id(key text) returns uuid language sql stable as $$ select v from t4.ids where k = key $$;
create function t4.who(key text, aal text default 'aal2') returns void language plpgsql as $$
begin
  perform set_config('request.jwt.claims', json_build_object('sub', t4.id(key), 'role', 'authenticated', 'aal', aal)::text, false);
end $$;
create function t4.data(extra jsonb default '{}') returns jsonb language sql stable as $$
  select jsonb_build_object('date', (now() at time zone 'Africa/Cairo')::date::text, 'station', 'Hot kitchen',
    'result', 'Observation') || extra $$;
create function t4.mk(type text, extra jsonb default '{}', client uuid default gen_random_uuid(), amends uuid default null) returns uuid
language sql as $$
  select public.create_record(t4.id('P1'), t4.id('OUT1'), type, (now() at time zone 'Africa/Cairo')::date, t4.data(extra), client, amends) $$;
create function t4.ver(r uuid) returns int language sql stable as $$ select current_version from public.haccp_records where id = r $$;
grant execute on all functions in schema t4 to authenticated, anon;

insert into t4.ids values
 ('O', '00000000-0000-0000-0000-0000000000a0'), ('A', '00000000-0000-0000-0000-0000000000a1'),
 ('F', '00000000-0000-0000-0000-0000000000a2'), ('F2', '00000000-0000-0000-0000-0000000000a8'),
 ('S', '00000000-0000-0000-0000-0000000000a3'), ('E', '00000000-0000-0000-0000-0000000000a4'),
 ('X', '00000000-0000-0000-0000-0000000000a6'),
 ('P1', '10000000-0000-0000-0000-000000000001'), ('P2', '10000000-0000-0000-0000-000000000002'),
 ('OUT1', '20000000-0000-0000-0000-000000000001'), ('OUT2', '20000000-0000-0000-0000-000000000002');
insert into auth.users (id, raw_user_meta_data) select v, jsonb_build_object('full_name', 'User ' || k) from t4.ids where k not like 'P%' and k not like 'OUT%';
insert into public.admin_roles values (t4.id('O'), 'owner') on conflict do nothing;
select t4.who('O');
set role authenticated;
insert into public.properties (id, name, country_code) values (t4.id('P1'), 'Hotel One', 'EG'), (t4.id('P2'), 'Hotel Two', 'AE');
insert into public.outlets (id, property_id, name) values (t4.id('OUT1'), t4.id('P1'), 'Main'), (t4.id('OUT2'), t4.id('P2'), 'Other');
update public.profiles set active = true where true;
insert into public.memberships (user_id, property_id, role)
select t4.id(k), t4.id(p), r::public.app_role from (values ('A','P1','admin'), ('F','P1','food_safety_manager'),
  ('F2','P1','food_safety_manager'), ('S','P1','supervisor'), ('E','P1','employee'), ('X','P2','employee')) x(k,p,r);

-- ---------- privileges
select t4.who('E', 'aal1');
select t4.fails($q$insert into public.haccp_records (record_no, property_id, outlet_id, record_type, record_date, data, created_by)
  values ('x', t4.id('P1'), t4.id('OUT1'), 'other', current_date, t4.data(), t4.id('E'))$q$, '42501', 'direct record insert is refused (RPC only)');
select t4.fails($q$select public.verify_integrity()$q$, '42501', 'employee cannot run the integrity check');
select t4.fails($q$select * from private.audit_chain_head$q$, '42501', 'API roles cannot read the chain head');

-- ---------- validation: H2 H3 H4
select t4.fails($q$select t4.mk('other', '{"result":""}')$q$, '22023', 'H4 a result must be chosen');
select t4.fails($q$select t4.mk('other', '{"result":"deviation - reworded"}')$q$, '22023', 'H2 reworded result is refused');
select t4.fails($q$select t4.mk('cooking_core_temperature', '{"result":"Compliant","reading":"20","unit":"C","limit":"≥74"}')$q$,
  '22023', 'H3 Compliant is refused when no approved limit exists');
select t4.fails($q$select public.set_critical_limit(t4.id('P1'), null, 'cooking_core_temperature', '', 'C', 74, null, 'test fixture only')$q$,
  '42501', 'employee cannot approve a limit');
-- values below are TEST FIXTURES, not food-safety guidance
select t4.who('F');
select public.set_critical_limit(t4.id('P1'), null, 'cooking_core_temperature', '', 'C', 74, null, 'test fixture only');
select public.set_critical_limit(t4.id('P1'), null, 'receiving_supplier_approval', '', 'C', null, 5, 'test fixture only');
select public.set_critical_limit(t4.id('P1'), null, 'chiller_freezer_cold_room', '', 'C', null, 5, 'test fixture only');
select t4.who('F', 'aal1');
select t4.fails($q$select public.set_critical_limit(t4.id('P1'), null, 'reheating', '', 'C', 1, null, 'test fixture only')$q$,
  '42501', 'MFA is required to approve a limit');
select t4.who('E', 'aal1');
select t4.fails($q$select t4.mk('cooking_core_temperature', '{"result":"Compliant","reading":"20","unit":"C"}')$q$, '22023', 'H3 cooking 20 against min 74 cannot be Compliant');
select t4.fails($q$select t4.mk('cooking_core_temperature', '{"result":"Compliant","reading":"hot","unit":"C"}')$q$, '22023', 'H3 non-numeric reading refused');
select t4.fails($q$select t4.mk('cooking_core_temperature', '{"result":"Compliant","reading":"75","unit":"F"}')$q$, '22023', 'unit must match the approved limit');
select t4.fails($q$select t4.mk('cooling_blast_chilling', '{"reading":"3","unit":"C","start":"abc","end":"3"}')$q$, '22023', 'H3 cooling start=abc refused');
select t4.fails($q$select t4.mk('chiller_freezer_cold_room', '{"result":"Deviation","reading":"9","unit":"C"}')$q$, '22023', 'a deviation needs action and disposition');
insert into t4.ids values ('ok', t4.mk('cooking_core_temperature', '{"result":"Compliant / مطابق","reading":"٧٥","unit":"°C","verified":"Fake Boss","supervisor":"Fake","by":"Somebody Else"}'));
select t4.ok((select data ->> 'by' = 'User E' and not data ? 'verified' and not data ? 'supervisor' and data ->> 'limit' like 'min 74%'
  from public.haccp_records where id = t4.id('ok')), 'H5 recorder name and limit come from the server; typed reviewer names are dropped');

-- ---------- idempotency, duplicates, numbering
insert into t4.ids values ('cid', gen_random_uuid());
insert into t4.ids values ('o1', t4.mk('other', '{"notes":"one"}', t4.id('cid')));
select t4.ok(t4.mk('other', '{"notes":"one"}', t4.id('cid')) = t4.id('o1'), 'retry with the same client id returns the same record');
select t4.fails($q$select t4.mk('other', '{"notes":"changed"}', t4.id('cid'))$q$, 'PT409', 'same client id with other data is a conflict');
insert into t4.ids values ('timed', t4.mk('other', '{"notes":"timed","time":"00:01"}'));
select t4.fails($q$select t4.mk('other', '{"notes":"timed","time":"00:01"}')$q$, 'PT409', 'L11 identical timed record is refused');
select t4.ok(t4.mk('other', '{"notes":"one"}') is not null, 'an identical check without a time is accepted as a second check');
insert into t4.ids values ('o2', t4.mk('other', '{"notes":"two"}'));
reset role;
select t4.ok((select max(right(record_no, 5)::int) = count(*) from public.haccp_records), 'L7 numbers have no gaps after rejected inserts');
set role authenticated;

-- ---------- time rules
select t4.fails($q$select public.create_record(t4.id('P1'), t4.id('OUT1'), 'other', current_date + 2, t4.data(jsonb_build_object('date', (current_date+2)::text)), gen_random_uuid())$q$, '22023', 'future record date refused');
select t4.fails($q$select public.create_record(t4.id('P1'), t4.id('OUT1'), 'other', current_date - 40, t4.data(jsonb_build_object('date', (current_date-40)::text)), gen_random_uuid())$q$, '22023', 'L4 very old record date refused');
select t4.fails($q$select t4.mk('other', '{"time":"25:99"}')$q$, '22023', 'malformed time refused');
select t4.fails($q$select t4.mk('other', '{"prepared":"2999-01-01"}')$q$, '22023', 'future prepared date refused');
select t4.fails($q$select t4.mk('other', '{"prepared":"2026-01-02","discard":"2026-01-01"}')$q$, '22023', 'L11 discard before preparation refused');
select t4.fails($q$select public.create_record(t4.id('P2'), t4.id('OUT2'), 'other', current_date, t4.data(), gen_random_uuid())$q$, '42501', 'no records in another property');
select t4.who('X', 'aal1');
select t4.ok((select count(*) = 0 from public.haccp_records) and (select count(*) = 0 from public.critical_limits), 'another property sees no records or limits');

-- ---------- versioned review: H1
select t4.who('E', 'aal1');
select public.amend_record(t4.id('o1'), 1, t4.data('{"notes":"one edited"}'), 'fixed a typo');
select t4.fails($q$select public.amend_record(t4.id('o1'), 1, t4.data('{"notes":"stale"}'), 'stale tab')$q$, 'PT409', 'C3 amend from a stale version is refused');
select t4.who('S', 'aal1');
select t4.fails($q$select public.review_record(t4.id('o1'), 2, 'approved')$q$, '42501', 'MFA is required to review');
select t4.who('S');
select t4.fails($q$select public.review_record(t4.id('o1'), 1, 'approved')$q$, 'PT409', 'H1 approval of an unseen version is refused');
select public.review_record(t4.id('o1'), 2, 'approved');
select t4.ok((select status = 'approved' from public.haccp_records where id = t4.id('o1')), 'the seen version is approved');

-- ---------- deviation + CAPA life cycle: H12 M3
select t4.who('E', 'aal1');
insert into t4.ids values ('dev', t4.mk('chiller_freezer_cold_room', '{"result":"Deviation / انحراف","reading":"9","unit":"C","action":"moved stock","disposition":"Held"}'));
select public.amend_record(t4.id('dev'), 1, t4.data('{"result":"Observation","reading":"4","unit":"C"}'), 'try to hide it');
select t4.ok((select is_deviation from public.haccp_records where id = t4.id('dev')), 'H2 a deviation stays a deviation after editing');
select t4.who('S');
select t4.fails($q$select public.review_record(t4.id('dev'), 2, 'approved')$q$, '42501', 'supervisor cannot approve a deviation');
select t4.who('F');
select t4.fails($q$select public.review_record(t4.id('dev'), 2, 'approved')$q$, '22023', 'deviation needs a corrective action before approval');
select t4.who('S');
insert into t4.ids values ('ca', public.create_corrective_action(t4.id('dev'), 'repair the chiller', t4.id('E'), now() + interval '1 day'));
select t4.who('E', 'aal1');
select public.advance_corrective_action(t4.id('ca'), 'open', 'in_progress', 'door seal failed');
select t4.fails($q$select public.advance_corrective_action(t4.id('ca'), 'in_progress', 'verified', 'self check')$q$, '42501', 'owner cannot verify own action');
select t4.who('S');
select t4.fails($q$select public.advance_corrective_action(t4.id('ca'), 'in_progress', 'verified', 'creator check')$q$, '42501', 'M3 creator cannot verify');
select t4.who('F', 'aal1');
select t4.fails($q$select public.advance_corrective_action(t4.id('ca'), 'in_progress', 'verified', 'no mfa')$q$, '42501', 'MFA is required to verify');
select t4.who('F');
select public.advance_corrective_action(t4.id('ca'), 'in_progress', 'verified', 'three readings in range');
select t4.fails($q$select public.advance_corrective_action(t4.id('ca'), 'verified', 'closed', 'same person')$q$, '42501', 'M3 verifier cannot close');
select t4.who('F2');
select t4.fails($q$select public.advance_corrective_action(t4.id('ca'), 'open', 'closed', 'stale screen')$q$, 'PT409', 'stale corrective action state refused');
select public.advance_corrective_action(t4.id('ca'), 'verified', 'in_progress', 'recurred, reopen');
select t4.who('F');
select public.advance_corrective_action(t4.id('ca'), 'in_progress', 'verified', 'seal replaced, in range');
select t4.who('F2');
select public.advance_corrective_action(t4.id('ca'), 'verified', 'closed', 'closure reviewed');
select t4.ok((select status = 'closed' and verified_by <> closed_by from public.corrective_actions where id = t4.id('ca')), 'CAPA full cycle with reopen completes');
select public.review_record(t4.id('dev'), 2, 'approved');
select t4.ok((select status = 'approved' from public.haccp_records where id = t4.id('dev')), 'deviation approved after CAPA');

-- ---------- review findings
select t4.who('E', 'aal1');
select t4.fails($q$select t4.mk('receiving_supplier_approval', '{"result":"Compliant","reading":"25","unit":"C"}')$q$, '22023', 'receiving 25 against max 5 cannot be Compliant');
select t4.fails($q$select t4.mk('receiving_supplier_approval', '{"result":"Compliant","item":"raw chicken"}')$q$, '22023', 'under a limit, a delivery without a temperature cannot be Compliant');
insert into t4.ids values ('nr', t4.mk('receiving_supplier_approval', '{"result":"Observation","item":"rice","limitFlag":"spoofed"}'));
select t4.ok((select data ->> 'limitFlag' like 'no reading%' from public.haccp_records where id = t4.id('nr')), 'a delivery without a temperature is stored and flagged');
select t4.who('S');
select t4.fails($q$select public.review_record(t4.id('nr'), 1, 'approved')$q$, '42501', 'a flagged record needs a Food Safety Manager');
select t4.who('E', 'aal1');
select t4.who('F');
select public.set_critical_limit(t4.id('P1'), null, 'reheating', 'Soup', 'C', 75, null, 'test fixture only');
select t4.who('E', 'aal1');
select t4.fails($q$select t4.mk('reheating', '{"result":"Compliant","reading":"30","unit":"C","parameter":"sooup"}')$q$, '22023', 'a mistyped parameter cannot be Compliant');
insert into t4.ids values ('um', t4.mk('reheating', '{"reading":"30","unit":"C","parameter":"sooup"}'));
select t4.ok((select data ->> 'limitFlag' like 'parameter matches%' from public.haccp_records where id = t4.id('um')), 'an unmatched parameter is flagged for the manager');
insert into t4.ids values ('d2', t4.mk('other', '{"result":"Deviation","action":"a","disposition":"Held","notes":"chain"}'));
select t4.fails($q$select t4.mk('pest_control', '{}', gen_random_uuid(), t4.id('d2'))$q$, '22023', 'a correction cannot change the record type');
select t4.who('S');
insert into t4.ids values ('ca2', public.create_corrective_action(t4.id('d2'), 'fix the cause', t4.id('E'), now() + interval '1 day'));
select t4.who('F');
select t4.fails($q$select public.review_record(t4.id('d2'), 1, 'approved')$q$, '22023', 'an action that is only open does not allow approval');
insert into t4.ids values ('d3', t4.mk('other', '{"notes":"chain corrected"}', gen_random_uuid(), t4.id('d2')));
select t4.who('E', 'aal1');
select public.advance_corrective_action(t4.id('ca2'), 'open', 'in_progress', 'cause found');
select t4.who('S');
select t4.ok((select is_deviation from public.haccp_records where id = t4.id('d3')), 'a correction of a deviation stays a deviation');
select t4.who('F2');
select t4.fails($q$select public.void_record(t4.id('d2'), 1, 'void the middle')$q$, 'PT409', 'a superseded record cannot be voided before its correction');
select t4.who('F2');
select public.void_record(t4.id('d3'), 1, 'wrong correction');
select t4.ok((select superseded_by is null from public.haccp_records where id = t4.id('d2')), 'voiding a correction restores the original');
select t4.who('F');
insert into t4.ids values ('d4', t4.mk('other', '{"notes":"chain corrected by manager"}', gen_random_uuid(), t4.id('d2')));
select t4.who('E', 'aal1');
select t4.fails($q$select t4.mk('pest_control', '{"notes":"one"}', t4.id('cid'))$q$, 'PT409', 'client id reuse with another record type is a conflict');
select t4.who('F2');
select public.review_record(t4.id('d4'), 1, 'approved');
select t4.ok((select status = 'approved' from public.haccp_records where id = t4.id('d4')), 'the action on the original counts for its correction');
reset role;
insert into t4.ids values ('nrm', gen_random_uuid());

-- ---------- void / supersede / amends
select t4.who('F');
insert into t4.ids values ('fdev', t4.mk('other', '{"result":"Deviation","action":"a","disposition":"Held"}'));
select t4.fails($q$select public.void_record(t4.id('fdev'), 1, 'my own deviation')$q$, '42501', 'M3 a manager cannot void their own deviation');
select t4.who('F2');
select public.void_record(t4.id('fdev'), 1, 'entered in the wrong outlet');
select t4.fails($q$select public.create_corrective_action(t4.id('fdev'), 'on a voided one', t4.id('E'), now() + interval '1 day')$q$, 'PT409', 'M3 no corrective action on a voided record');
select t4.fails($q$select public.amend_record(t4.id('fdev'), 1, t4.data(), 'edit voided')$q$, '42501', 'voided record cannot be amended');
select t4.who('E', 'aal1');
insert into t4.ids values ('fix', t4.mk('other', '{"notes":"two corrected"}', gen_random_uuid(), t4.id('o2')));
select t4.ok((select superseded_by = t4.id('fix') from public.haccp_records where id = t4.id('o2')), 'H12 the corrected record is marked superseded');
select t4.fails($q$select t4.mk('other', '{"notes":"again"}', gen_random_uuid(), t4.id('o2'))$q$, 'PT409', 'a superseded record cannot be superseded twice');
select t4.who('X', 'aal1');
select t4.fails($q$select public.create_record(t4.id('P2'), t4.id('OUT2'), 'other', current_date, t4.data(), gen_random_uuid(), t4.id('o1'))$q$, '22023', 'M5 cannot link to another property record');

-- ---------- administration: M4 L1 L5 L6
select t4.who('A');
select t4.fails($q$insert into public.memberships (user_id, property_id, role) values (t4.id('E'), t4.id('P1'), 'food_safety_manager')$q$, '42501', 'M4 property admin cannot grant Food Safety Manager');
select t4.fails($q$update public.memberships set active = false where user_id = t4.id('F')$q$, '42501', 'M4 property admin cannot disable a manager');
select t4.fails($q$insert into public.memberships (user_id, property_id, role) values (t4.id('X'), t4.id('P1'), 'employee')$q$, '42501', 'M4 admin cannot attach another property''s account');
select t4.who('O');
select t4.fails($q$update public.properties set timezone = 'Mars/Base' where id = t4.id('P1')$q$, '22023', 'L1 unknown time zone refused');
select t4.fails($q$update public.outlets set property_id = t4.id('P2') where id = t4.id('OUT1')$q$, '42501', 'L5 outlet cannot move property');
update public.record_types set active = false where code = 'pest_control';
select t4.who('E', 'aal1');
select t4.fails($q$select t4.mk('pest_control')$q$, '22023', 'L6 inactive record type refused');

-- ---------- service_role, truncate, grants
reset role;
select t4.ok(not exists (select 1 from unnest(array['haccp_records','haccp_record_versions','record_reviews','corrective_actions','audit_log']) t,
  unnest(array['INSERT','UPDATE','DELETE','TRUNCATE']) p, unnest(array['service_role','authenticated','anon']) r
  where has_table_privilege(r, 'public.' || t, p)), 'M2 no API role can write history tables directly');
select t4.fails($q$truncate public.corrective_actions$q$, '42501', 'M2 corrective actions cannot be truncated');
select t4.ok((select count(*) >= 1 from public.audit_log where table_name = 'admin_roles'), 'L8 owner registry changes are audited');
select t4.ok((select bool_and(relforcerowsecurity) from pg_class where relname in ('haccp_records','audit_log','memberships')), 'L9 row security is forced');

-- ---------- tamper detection: H14. Each attack is made by the database owner and rolled back.
select set_config('request.jwt.claims', '', false);
select t4.ok((select count(*) = 0 from public.verify_integrity()), 'clean history verifies');
create function t4.tamper(sql text, expected text, name text) returns void language plpgsql as $$
declare found boolean := false;
begin
  begin
    set local session_replication_role = replica;  -- disables the protective triggers, as a hostile owner would
    execute sql;
    set local session_replication_role = origin;
    select exists (select 1 from public.verify_integrity() v where v.problem = expected) into found;
    raise exception 'rollback';
  exception when raise_exception then null;
  end;
  perform t4.ok(found, name);
end $$;
select t4.tamper($q$delete from public.audit_log where id = (select max(id) from public.audit_log)$q$, 'audit_tail_mismatch', 'audit tail deletion detected');
select t4.tamper($q$update public.audit_log set actor_role = 'tampered' where id = (select min(id) from public.audit_log where hash_version = 2)$q$, 'audit_chain_broken', 'audit edit detected');
select t4.tamper($q$update public.audit_log set actor_role = 'tampered' where id = (select min(id) from public.audit_log where hash_version = 1)$q$, 'audit_sealed_history_changed', 'edit of a sealed format 1 row detected');
select t4.tamper($q$delete from public.haccp_record_versions where record_id = t4.id('dev') and version = 2$q$, 'record_differs_from_latest_version', 'deleting the latest version detected');
select t4.tamper($q$delete from public.haccp_record_versions where record_id = t4.id('ok'); delete from public.haccp_records where id = t4.id('ok')$q$, 'audited_row_missing', 'deleting a whole record detected');
select t4.tamper($q$insert into public.haccp_record_versions (record_id, version, data, changed_by, changed_at, reason, prev_hash, hash, hash_version)
  select record_id, 2, data, changed_by, changed_at, 'forged', hash,
    encode(sha256(convert_to(hash || '|v2|' || record_id::text || '|2|' || data::text || '|' || changed_by::text || '|forged|' || extract(epoch from changed_at)::text, 'UTF8')), 'hex'), 2
  from public.haccp_record_versions where record_id = t4.id('ok') and version = 1;
  update public.haccp_records set current_version = 2 where id = t4.id('ok')$q$, 'version_without_audit_entry', 'forged version with a correct hash detected');
select t4.tamper($q$update public.haccp_records set status = 'approved' where id = t4.id('ok')$q$, 'row_differs_from_audit', 'silent status change detected');
select t4.tamper($q$delete from public.record_reviews where record_id = t4.id('o1')$q$, 'audited_row_missing', 'deleted review detected');
select t4.tamper($q$update public.corrective_actions set effectiveness_check = 'rewritten' where id = t4.id('ca')$q$, 'row_differs_from_audit', 'rewritten effectiveness check detected');
select t4.tamper($q$update public.critical_limits set max_value = 99 where max_value is not null$q$, 'row_differs_from_audit', 'raised limit detected');
select t4.tamper($q$update public.memberships set role = 'food_safety_manager' where user_id = t4.id('E')$q$, 'row_differs_from_audit', 'silent promotion detected');
select t4.tamper($q$insert into public.admin_roles values (t4.id('E'), 'owner')$q$, 'row_without_audit_entry', 'silent new owner detected');
select t4.who('O');
insert into public.memberships (user_id, property_id, role) values (t4.id('X'), t4.id('P2'), 'supervisor');
delete from public.memberships where user_id = t4.id('X') and role = 'supervisor';
select set_config('request.jwt.claims', '', false);
select t4.ok((select count(*) = 0 from public.verify_integrity()), 'a legitimate delete of master data is not reported');
select t4.ok((select count(*) = 0 from public.verify_integrity()) and public.verify_audit_chain() is null, 'history is intact after the rolled-back attacks');
-- ---------- M3: the manager who opened an action cannot close it
select t4.who('F');
set role authenticated;
insert into t4.ids values ('d9', t4.mk('other', '{"result":"Deviation","action":"a","disposition":"Held","notes":"m3"}'));
insert into t4.ids values ('ca9', public.create_corrective_action(t4.id('d9'), 'opened by a manager', t4.id('E'), now() + interval '1 day'));
select t4.who('E', 'aal1');
select public.advance_corrective_action(t4.id('ca9'), 'open', 'in_progress', 'cause found');
select t4.who('S');
select public.advance_corrective_action(t4.id('ca9'), 'in_progress', 'verified', 'checked and fine');
select t4.who('F');
select t4.fails($q$select public.advance_corrective_action(t4.id('ca9'), 'verified', 'closed', 'closing my own')$q$, '42501', 'M3 the opener cannot close the action');
reset role;

-- ---------- L2, L3, L10, M6
select t4.ok(private.local_horizon('2026-10-29 21:30+00', 'Africa/Cairo') = timestamp '2026-10-30 00:35'
  and timestamptz '2026-10-29 21:30+00' at time zone 'Africa/Cairo' = timestamp '2026-10-29 23:30', 'L2 the repeated autumn hour is not treated as the future');
select t4.ok(not exists (select 1 from unnest(array['anon','authenticated','service_role']) r, unnest(array['public.record_no_seq','public.audit_log_id_seq','public.record_reviews_id_seq','public.haccp_record_versions_id_seq']) q
    where has_sequence_privilege(r, q, 'UPDATE') or has_sequence_privilege(r, q, 'USAGE'))
  and not exists (select 1 from unnest(array['public.v_record_day_summary','public.v_corrective_actions_status']) v where has_table_privilege('anon', v, 'SELECT') or has_table_privilege('authenticated', v, 'UPDATE')),
  'L10 no leftover sequence or view privileges');
select set_config('request.jwt.claims', '', false);
select t4.tamper($q$insert into public.audit_log (at, actor_role, action, table_name, prev_hash, hash, hash_version)
  values (now(), 'x', 'INSERT', 'haccp_records', 'a', 'b', 1)$q$, 'audit_format1_after_seal', 'M6 a format 1 row forged after the seal is detected');
select t4.who('E', 'aal1');
set role authenticated;
select t4.fails($q$select t4.mk('other', '{"time":"00:01","checkTime":"00:00","notes":"l3a"}')$q$, '22023', 'L3 a check time before the start means after midnight, so it is in the future today');
select t4.ok(public.create_record(t4.id('P1'), t4.id('OUT1'), 'other', (now() at time zone 'Africa/Cairo')::date - 1,
  t4.data(jsonb_build_object('date', ((now() at time zone 'Africa/Cairo')::date - 1)::text, 'time', '23:59', 'checkTime', '00:00', 'notes', 'l3b')), gen_random_uuid()) is not null,
  'L3 the same pair is accepted for yesterday');
reset role;
select 'ALL CHECKS 40 DONE';
