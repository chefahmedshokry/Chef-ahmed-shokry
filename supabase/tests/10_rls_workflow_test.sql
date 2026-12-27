-- Behavioural tests for schema, RLS, workflow, audit. Every check either prints PASS or aborts with FAIL.
\set ON_ERROR_STOP on
create schema t;
grant usage on schema t to authenticated, anon;
create table t.ctx (k text primary key, v text);
grant all on t.ctx to authenticated;

create function t.ok(cond boolean, name text) returns void language plpgsql as $$
begin
  if cond is not true then raise exception 'FAIL: %', name; end if;
  raise notice 'PASS: %', name;
end $$;
create function t.as_user(uid uuid, aal text default 'aal1') returns void language plpgsql as $$
begin
  perform set_config('request.jwt.claims', json_build_object('sub', uid, 'role', 'authenticated', 'aal', aal)::text, true);
  set local role authenticated;
end $$;
-- Negative assertions must identify the expected SQLSTATE; an arbitrary exception is never a pass.
create function t.fails(stmt text, expected_sqlstate text, expected_message_pattern text default null)
returns boolean language plpgsql as $func$
declare actual_sqlstate text; actual_message text;
begin
  if expected_sqlstate is null or length(expected_sqlstate) <> 5 then
    raise exception 'FAIL: t.fails requires an explicit five-character expected SQLSTATE';
  end if;
  begin
    execute stmt;
  exception when others then
    get stacked diagnostics actual_sqlstate = returned_sqlstate, actual_message = message_text;
    if actual_sqlstate <> expected_sqlstate then
      raise exception 'FAIL: unexpected SQLSTATE %, expected %: %', actual_sqlstate, expected_sqlstate, actual_message;
    end if;
    if expected_message_pattern is not null and actual_message !~ expected_message_pattern then
      raise exception 'FAIL: error message "%" does not match expected pattern "%"', actual_message, expected_message_pattern;
    end if;
    return true;
  end;
  raise exception 'FAIL: statement unexpectedly succeeded; expected SQLSTATE %', expected_sqlstate;
end $func$;

-- RLS can silently filter UPDATE/DELETE to zero rows instead of raising an exception.
create function t.expect_row_count(stmt text, expected_rows bigint) returns void
language plpgsql as $func$
declare actual_rows bigint;
begin
  execute stmt;
  get diagnostics actual_rows = row_count;
  if actual_rows <> expected_rows then
    raise exception 'FAIL: expected % affected rows, got % for: %', expected_rows, actual_rows, stmt;
  end if;
  raise notice 'PASS: expected affected-row count %', expected_rows;
end $func$;
create function t.n(stmt text) returns bigint language plpgsql as $$
declare c bigint;
begin execute 'select count(*) from (' || stmt || ') q' into c; return c; end $$;
grant execute on all functions in schema t to authenticated, anon;

do $$
declare
  O uuid := '00000000-0000-0000-0000-0000000000a0';  -- owner
  A uuid := '00000000-0000-0000-0000-0000000000a1';  -- administrator
  F uuid := '00000000-0000-0000-0000-0000000000a2';  -- food safety manager
  S uuid := '00000000-0000-0000-0000-0000000000a3';  -- supervisor
  E1 uuid := '00000000-0000-0000-0000-0000000000a4'; -- employee
  E2 uuid := '00000000-0000-0000-0000-0000000000a5'; -- employee
  X uuid := '00000000-0000-0000-0000-0000000000a6';  -- member of another property
  Z uuid := '00000000-0000-0000-0000-0000000000a7';  -- inactive account
  P1 uuid; P2 uuid; OUT1 uuid; OUT2 uuid; OUT3 uuid;
  r1 uuid; r2 uuid; r3 uuid; ca uuid; v bigint;
  d text := current_date::text;
begin
  -- ---------- setup (as the database superuser, like the SQL editor)
  insert into auth.users (id, email, raw_user_meta_data) values
    (O, 'o@x', '{"full_name":"Owner"}'), (A, 'a@x', '{}'), (F, 'f@x', '{}'), (S, 's@x', '{}'),
    (E1, 'e1@x', '{}'), (E2, 'e2@x', '{}'), (X, 'x@x', '{}'), (Z, 'z@x', '{}'),
    ('00000000-0000-0000-0000-0000000000b3', 'sibling-profile@x', '{}'),
    ('00000000-0000-0000-0000-0000000000b4', 'disabled-profile@x', '{}');
  perform t.ok((select count(*) from public.profiles) = 10 and (select count(*) from public.profiles where active) = 0,
    'new auth users get an INACTIVE profile automatically');
  insert into public.admin_roles (user_id, role, created_at) values (O, 'owner', now());
  perform t.as_user(O, 'aal2');
  insert into public.properties (name, country_code) values ('Hotel One', 'EG') returning id into P1;
  insert into public.properties (name, country_code) values ('Hotel Two', 'AE') returning id into P2;
  insert into public.outlets (property_id, name) values (P1, 'Main kitchen') returning id into OUT1;
  insert into public.outlets (property_id, name) values (P2, 'Other kitchen') returning id into OUT2;
  update public.profiles set active = true where id in (A, F, S, E1, E2, X);
  insert into public.memberships (user_id, property_id, role) values
    (A, P1, 'admin'), (F, P1, 'food_safety_manager'), (S, P1, 'supervisor'),
    (E1, P1, 'employee'), (E2, P1, 'employee'), (X, P2, 'employee'),
    (E2, P2, 'employee'); -- one account is intentionally a member of both properties
  reset role;
  perform t.ok(t.n('select 1 from public.memberships') = 7, 'owner created properties, outlets, profiles activation and memberships');

  -- ---------- owner needs MFA
  perform t.as_user(O, 'aal1');
  perform t.ok(t.n('select 1 from public.properties') = 0, 'owner WITHOUT an MFA session (aal1) sees nothing');
  reset role;

  -- ---------- roles cannot escalate
  perform t.as_user(E1);
  perform t.ok(t.fails('insert into public.admin_roles (user_id, role) values (''' || E1 || ''',''owner'')', '42501'), 'employee cannot make themselves owner');
  perform t.ok(t.fails('insert into public.memberships (user_id, property_id, role) values (''' || E1 || ''',''' || P1 || ''',''admin'')', '42501'),
    'employee cannot grant themselves a role');
  perform t.ok(t.fails('update public.profiles set active = false where id = ''' || E1 || '''', '42501'), 'employee cannot deactivate/activate accounts');
  reset role;
  perform t.as_user(A, 'aal2');
  perform t.ok(t.fails('insert into public.memberships (user_id, property_id, role) values (''' || A || ''',''' || P1 || ''',''food_safety_manager'')', '42501'),
    'administrator cannot grant themselves another role');
  insert into public.memberships (user_id, property_id, role, granted_by) values (Z, P1, 'employee', X);
  perform t.ok((select granted_by = A from public.memberships where user_id = Z and property_id = P1),
    'membership grantor is server-derived from the authenticated administrator');
  update public.memberships set granted_by = X where user_id = Z and property_id = P1;
  perform t.ok((select granted_by = A from public.memberships where user_id = Z and property_id = P1),
    'membership grantor cannot be rewritten');
  update public.profiles set active = false where id = E2;
  get diagnostics v = row_count;
  perform t.ok(v = 0,
    'property administrator cannot update a global profile shared across properties');
  update public.memberships set active = false where user_id = E2 and property_id = P1;
  get diagnostics v = row_count;
  raise notice 'DIAG membership update: row_count=%, P1 visible active=%, P2 visible active=%, profile active=%',
    v,
    (select m.active from public.memberships m where m.user_id = E2 and m.property_id = P1),
    (select m.active from public.memberships m where m.user_id = E2 and m.property_id = P2),
    (select p.active from public.profiles p where p.id = E2);
  perform t.ok(v = 1,
    'property administrator update affects exactly one target membership row');
  perform t.ok((select active from public.memberships where user_id = E2 and property_id = P1) = false,
    'property administrator deactivates the target property membership');
  perform t.ok((select active from public.profiles where id = E2) = true,
    'property administrator cannot deactivate the global profile');
  update public.profiles set full_name = 'Changed by property admin' where id = E2;
  get diagnostics v = row_count;
  perform t.ok(v = 0 and (select full_name from public.profiles where id = E2) is distinct from 'Changed by property admin',
    'property administrator cannot rewrite a global profile shared across properties');
  update public.profiles set full_name = 'Self edited' where id = A;
  perform t.ok((select full_name from public.profiles where id = A) = 'Self edited',
    'user can still edit their own global profile');
  perform t.ok(t.n('select 1 from public.profiles where id = ''' || E2 || '''') = 1,
    'property administrator can still read the profile of a member just deactivated in that property');
  perform t.ok(t.n('select 1 from public.profiles where id = ''' || X || '''') = 0,
    'property administrator cannot enumerate profiles belonging only to another property');
  reset role;
  -- Create a second outlet in the same property for a true sibling-outlet isolation test.
  insert into public.outlets (property_id, name)
  values (P1, 'Second kitchen') returning id into OUT3;
  -- An outlet-scoped administrator may see colleagues in the same outlet,
  -- but not a profile belonging only to a sibling outlet.
  perform t.as_user(O, 'aal2');
  update public.profiles set active = true where id = '00000000-0000-0000-0000-0000000000b3';
  update public.memberships set outlet_id = OUT1, role = 'admin'
  where user_id = S and property_id = P1;
  update public.memberships set outlet_id = OUT1
  where user_id = E2 and property_id = P1;
  insert into public.memberships (user_id, property_id, outlet_id, role)
  values ('00000000-0000-0000-0000-0000000000b3', P1, OUT3, 'employee');
  -- An active membership must not expose a globally disabled profile to colleagues.
  update public.profiles set active = true where id = '00000000-0000-0000-0000-0000000000b4';
  insert into public.memberships (user_id, property_id, outlet_id, role)
  values ('00000000-0000-0000-0000-0000000000b4', P1, OUT1, 'employee');
  update public.profiles set active = false where id = '00000000-0000-0000-0000-0000000000b4';
  reset role;
  perform t.as_user(E1);
  perform t.ok(t.n('select 1 from public.profiles where id = ''00000000-0000-0000-0000-0000000000b4''') = 0,
    'colleague cannot read a globally disabled profile even while its membership remains active');
  reset role;
  perform t.as_user(S, 'aal2');
  perform t.ok(t.n('select 1 from public.profiles where id = ''' || E2 || '''') = 1,
    'outlet-scoped administrator can see a colleague in the same outlet');
  perform t.ok(t.n('select 1 from public.profiles where id = ''00000000-0000-0000-0000-0000000000b3''') = 0,
    'outlet-scoped administrator cannot enumerate a colleague from a sibling outlet');
  reset role;
  perform t.as_user(O, 'aal2');
  update public.memberships set outlet_id = null, role = 'supervisor'
  where user_id = S and property_id = P1;
  perform t.ok((select active from public.memberships where user_id = E2 and property_id = P2) = true,
    'deactivation in property one leaves the property two membership active');
  perform t.as_user(A, 'aal2');
  update public.memberships set active = true where user_id = E2 and property_id = P1;
  perform t.ok(t.fails('insert into public.memberships (user_id, property_id, outlet_id, role) values (''' || E2 || ''',''' || P1 || ''',''' || OUT2 || ''',''employee'')', '23503'),
    'membership cannot reference an outlet belonging to another property');
  perform t.ok(t.fails('update public.memberships set outlet_id = ''' || OUT2 || ''' where user_id = ''' || E2 || ''' and property_id = ''' || P1 || '''', '23503'),
    'membership outlet/property mismatch is rejected on update');
  perform t.expect_row_count('update public.profiles set active = false where id = ''' || X || '''', 0);
  reset role;
  perform t.ok((select active from public.profiles where id = X) = true, 'administrator cannot deactivate a user of another property (row is invisible to the update)');

  -- ---------- inactive account sees and does nothing
  perform t.as_user(Z);
  perform t.ok(t.n('select 1 from public.haccp_records') = 0 and t.n('select 1 from public.outlets') = 0, 'inactive account sees nothing');
  perform t.ok(t.fails('insert into public.haccp_records (property_id,outlet_id,record_type,record_date,data) values (''' || P1 || ''',''' || OUT1 || ''',''cooking_core_temperature'',''' || d || ''',''{"date":"' || d || '","station":"s","by":"z"}'')', '42501'),
    'inactive account cannot insert records');
  reset role;

  -- ---------- employee submits records
  perform t.as_user(E1);
  insert into public.haccp_records (property_id, outlet_id, record_type, record_date, data, created_by, status)
  values (P1, OUT1, 'cooking_core_temperature', current_date,
    jsonb_build_object('date', d, 'station', 'Hot line', 'by', 'E1', 'result', 'Compliant / مطابق', 'reading', '75'), E2, 'approved')
  returning id into r1;
  perform t.ok((select created_by from public.haccp_records where id = r1) = E1, 'created_by cannot be spoofed (forced to the real user)');
  perform t.ok((select status from public.haccp_records where id = r1) = 'submitted', 'status cannot be spoofed at insert (forced to submitted)');
  perform t.ok((select record_no from public.haccp_records where id = r1) ~ '^HACCP-[0-9]{8}-[0-9]{6}$', 'server generates the record number');
  insert into public.haccp_records (property_id, outlet_id, record_type, record_date, data)
  values (P1, OUT1, 'cooling_blast_chilling', current_date,
    jsonb_build_object('date', d, 'station', 'Cold', 'by', 'E1', 'result', 'Deviation / انحراف', 'reading', '12'))
  returning id into r2;
  perform t.ok((select is_deviation from public.haccp_records where id = r2), 'deviation flag is computed by the database');
  perform t.ok(t.fails('insert into public.haccp_records (property_id,outlet_id,record_type,record_date,data) values (''' || P1 || ''',''' || OUT1 || ''',''cooking_core_temperature'',''' || d || ''',''{"date":"' || d || '","station":"s","by":"b","hack":"x"}'')', '22023'),
    'unknown fields in record data are rejected');
  perform t.ok(t.fails('insert into public.haccp_records (property_id,outlet_id,record_type,record_date,data) values (''' || P1 || ''',''' || OUT1 || ''',''cooking_core_temperature'',''' || d || ''',''{"date":"1999-01-01","station":"s","by":"b"}'')', '22023'),
    'data.date must match record_date');
  perform t.ok(t.fails('insert into public.haccp_records (property_id,outlet_id,record_type,record_date,data) values (''' || P1 || ''',''' || OUT2 || ''',''cooking_core_temperature'',''' || d || ''',''{"date":"' || d || '","station":"s","by":"b"}'')', '23503')),
    'cannot write to an outlet of another property');
  perform t.ok(t.fails('insert into public.haccp_records (property_id,outlet_id,record_type,record_date,data) values (''' || P2 || ''',''' || OUT2 || ''',''cooking_core_temperature'',''' || d || ''',''{"date":"' || d || '","station":"s","by":"b"}'')', '42501'),
    'employee of property 1 cannot write into property 2');
  reset role;
  perform t.ok((select count(*) from public.haccp_record_versions where record_id = r1 and version = 1 and prev_hash = 'GENESIS') = 1,
    'version 1 with genesis hash was created automatically');
  perform t.ok((select changed_by from public.haccp_record_versions where record_id = r1 and version = 1) = E1,
    'initial version actor is forced to the authenticated record creator, not the supplied created_by value');
  perform t.ok(exists (
    select 1 from public.audit_log
    where table_name = 'haccp_records' and row_id = r1::text
      and property_id = P1 and outlet_id = OUT1 and actor = E1 and actor_role = 'employee'
  ), 'record audit captures the authenticated actor, property, outlet and membership role');


  -- ---------- corrective-action owner must be in the linked record's outlet
  perform t.as_user(O, 'aal2');
  update public.memberships set outlet_id = OUT3
  where user_id = E2 and property_id = P1 and role = 'employee';
  reset role;
  perform t.as_user(S, 'aal2');
  perform t.ok(t.fails(
    'insert into public.corrective_actions (record_id, property_id, description, owner_user, due_at) values ('''
      || r1 || ''',''' || P1 || ''',''Cross-outlet assignment test'',''' || E2 || ''', now() + interval ''1 day'')',
    '22023'
  ), 'cannot assign a corrective action to an employee scoped only to a sibling outlet');
  reset role;
  perform t.as_user(O, 'aal2');
  update public.memberships set outlet_id = OUT1
  where user_id = E2 and property_id = P1 and role = 'employee';
  reset role;

  -- Verify that the new verifier still accepts a historical v1 record-version digest.
  begin
    alter table public.haccp_record_versions disable trigger versions_no_update;
    update public.haccp_record_versions
    set hash_version = 1,
        hash = encode(sha256(convert_to(
          prev_hash || '|' || record_id::text || '|' || version::text || '|' ||
          data::text || '|' || changed_by::text || '|' ||
          extract(epoch from changed_at)::text, 'UTF8')), 'hex')
    where record_id = r1 and version = 1;
    alter table public.haccp_record_versions enable trigger versions_no_update;
    perform t.as_user(O, 'aal2');
    perform t.ok(public.verify_record_version_chain(r1) is null,
      'record-version verifier accepts the historical v1 hash format');
    reset role;
    raise exception 'rollback legacy record-version fixture';
  exception when others then
    if sqlerrm <> 'rollback legacy record-version fixture' then raise; end if;
  end;

  -- V2 must bind the human-readable reason into the version digest.
  begin
    alter table public.haccp_record_versions disable trigger versions_no_update;
    update public.haccp_record_versions
    set reason = reason || ' [tampered]'
    where record_id = r1 and version = (select max(version) from public.haccp_record_versions where record_id = r1);
    alter table public.haccp_record_versions enable trigger versions_no_update;
    perform t.as_user(O, 'aal2');
    v := public.verify_record_version_chain(r1);
    reset role;
    perform t.ok(v is not null, 'record-version verifier detects reason tampering');
    raise exception 'rollback record-version reason tampering';
  exception when others then
    if sqlerrm <> 'rollback record-version reason tampering' then raise; end if;
  end;

  -- ---------- visibility
  perform t.as_user(E2);
  perform t.ok(t.n('select 1 from public.haccp_records') = 0, 'another employee does not see colleagues'' records');
  reset role;
  perform t.as_user(S);
  perform t.ok(t.n('select 1 from public.haccp_records') = 2, 'supervisor sees the property''s records');
  reset role;
  perform t.as_user(X);
  perform t.ok(t.n('select 1 from public.haccp_records') = 0 and t.n('select 1 from public.haccp_record_versions') = 0, 'other property sees nothing (records, versions)');
  reset role;
  perform t.as_user(null);
  reset role;
  set local role anon;
  perform t.ok(t.fails('select 1 from public.haccp_records', '42501'), 'anonymous role has no table access at all');
  reset role;

  -- ---------- no direct update / delete
  perform t.as_user(E1);
  perform t.ok(t.fails('update public.haccp_records set data = ''{"date":"' || d || '","station":"x","by":"forged"}'' where id = ''' || r1 || '''', '42501'), 'direct UPDATE of a record is not granted to any API user');
  perform t.ok(t.fails('delete from public.haccp_records where id = ''' || r1 || '''', '42501'), 'direct DELETE is not granted');
  -- Adversarial test: authenticated can set arbitrary custom GUCs, so app.workflow
  -- is not an authorization credential. Table grants must still block direct writes.
  perform set_config('app.workflow', 'on', true);
  perform t.ok(current_setting('app.workflow', true) = 'on',
    'authenticated session can set the workflow GUC (not trusted as an identity proof)');
  perform t.ok(t.fails('update public.haccp_records set status = ''approved'' where id = ''' || r1 || '''', '42501'),
    'forged workflow GUC does not grant direct record UPDATE');
  perform set_config('app.workflow', 'off', true);
  reset role;
  perform t.ok(t.fails('update public.haccp_records set status = ''approved'' where id = ''' || r1 || '''', '42501'),
    'even a superuser UPDATE outside the workflow functions is refused');
  perform t.ok(t.fails('delete from public.haccp_records where id = ''' || r1 || '''', '42501'), 'even a superuser DELETE of a record is refused');
  perform t.ok(t.fails('update public.haccp_record_versions set reason = ''x'' where record_id = ''' || r1 || '''', '42501'), 'record versions are append-only');
  perform t.ok(t.fails('truncate public.haccp_record_versions', '42501'), 'record versions cannot be truncated');

  -- ---------- amend / review with separation of duties
  perform t.as_user(E1);
  perform public.amend_record(r1, jsonb_build_object('date', d, 'station', 'Hot line', 'by', 'E1', 'result', 'Compliant / مطابق', 'reading', '76'), 'probe reading corrected');
  perform t.ok((select current_version from public.haccp_records where id = r1) = 2, 'author amendment creates version 2');
  perform t.ok((select changed_by from public.haccp_record_versions where record_id = r1 and version = 2) = E1,
    'amendment version actor is derived from auth.uid()');
  perform t.ok(t.fails('select public.amend_record(''' || r1 || ''', ''{"date":"' || d || '","station":"s","by":"b"}'', ''x'')', '22023'), 'amendment needs a reason');
  perform t.ok(t.fails('select public.review_record(''' || r1 || ''', ''approved'', '''')', '42501'), 'an employee cannot review');
  reset role;
  perform t.ok((select count(*) from public.haccp_record_versions where record_id = r1) = 2
    and (select prev_hash from public.haccp_record_versions where record_id = r1 and version = 2) = (select hash from public.haccp_record_versions where record_id = r1 and version = 1),
    'version history is hash chained');
  perform t.as_user(E1);
  perform t.ok(t.fails('select public.verify_record_version_chain(''' || r1 || ''')', '42501'),
    'employee cannot inspect a record-version integrity chain');
  reset role;
  perform t.as_user(O, 'aal2');
  perform t.ok(public.verify_record_version_chain(r1) is null,
    'owner verifies the complete record-version hash chain');
  reset role;

  -- A privileged bypass of append-only protection must still be detected by the v2 digest.
  begin
    alter table public.haccp_record_versions disable trigger versions_no_update;
    update public.haccp_record_versions set reason = reason || ' [tampered]'
      where record_id = r1 and version = 1;
    alter table public.haccp_record_versions enable trigger versions_no_update;
    perform t.as_user(O, 'aal2');
    v := public.verify_record_version_chain(r1);
    reset role;
    perform t.ok(v = 1, 'tampering with a version reason is detected by the record-version verifier');
    raise exception 'rollback version tamper';
  exception when others then
    if sqlerrm <> 'rollback version tamper' then raise; end if;
  end;
  perform t.ok((select count(*) from pg_trigger where tgname = 'versions_no_update' and tgenabled = 'O') = 1,
    'record-version append-only trigger is enabled after tamper experiment');
  reset role;
  perform t.as_user(E2);
  perform t.ok(t.fails('select public.amend_record(''' || r1 || ''', ''{"date":"' || d || '","station":"s","by":"b"}'', ''not mine'')', '42501'), 'another employee cannot amend my record');
  reset role;

  perform t.as_user(S);
  perform public.review_record(r1, 'approved', 'ok');
  perform t.ok((select status from public.haccp_records where id = r1) = 'approved', 'supervisor approves a routine record');
  perform t.ok(t.fails('select public.review_record(''' || r2 || ''', ''approved'', '''')', '42501'), 'supervisor cannot approve a DEVIATION');
  reset role;
  perform t.as_user(E1);
  perform t.ok(t.fails('select public.amend_record(''' || r1 || ''', ''{"date":"' || d || '","station":"s","by":"b"}'', ''try to change approved'')', '42501'),
    'author cannot alter an approved record');
  reset role;
  perform t.as_user(F, 'aal1');
  perform t.ok(t.fails('select public.review_record(''' || r2 || ''', ''approved'', '''')', '42501'), 'Food Safety Manager WITHOUT MFA has no FSM rights');
  reset role;
  perform t.as_user(F, 'aal2');
  perform t.ok(t.fails('select public.review_record(''' || r2 || ''', ''rejected'', ''no'')', '23514'), 'rejection needs a real comment (check constraint)');
  perform public.review_record(r2, 'approved', 'corrective action agreed');
  perform t.ok((select status from public.haccp_records where id = r2) = 'approved', 'FSM (with MFA) approves a deviation');
  perform public.amend_record(r1, jsonb_build_object('date', d, 'station', 'Hot line', 'by', 'E1', 'result', 'Compliant / مطابق', 'reading', '77'), 'FSM correction after audit');
  perform t.ok((select status from public.haccp_records where id = r1) = 'submitted' and (select current_version from public.haccp_records where id = r1) = 3,
    'FSM amendment of an approved record creates version 3 and requires re-review');
  reset role;
  -- the author of the last version cannot review it, even as supervisor of the same property
  perform t.as_user(S);
  insert into public.haccp_records (property_id, outlet_id, record_type, record_date, data)
  values (P1, OUT1, 'cooking_core_temperature', current_date, jsonb_build_object('date', d, 'station', 'Hot', 'by', 'S', 'result', 'Compliant / مطابق'))
  returning id into r3;
  perform t.ok(t.fails('select public.review_record(''' || r3 || ''', ''approved'', '''')', '42501'), 'a supervisor cannot review their own record');
  reset role;

  -- ---------- void
  perform t.as_user(S);
  perform t.ok(t.fails('select public.void_record(''' || r3 || ''', ''cancel entry please'')', '42501'), 'a supervisor cannot void');
  reset role;
  perform t.as_user(F, 'aal2');
  perform t.ok(t.fails('select public.void_record(''' || r3 || ''', ''x'')', '22023'), 'void needs a reason');
  perform public.void_record(r3, 'entered on the wrong outlet');
  perform t.ok((select status from public.haccp_records where id = r3) = 'voided' and exists (select 1 from public.haccp_records where id = r3),
    'void keeps the record (status voided) and requires a reason');
  reset role;

  -- ---------- corrective actions
  perform t.as_user(E1);
  perform t.ok(t.fails('insert into public.corrective_actions (record_id,property_id,description,owner_user,due_at) values (''' || r2 || ''',''' || P1 || ''',''fix chiller'',''' || E1 || ''',now())', '42501'),
    'an employee cannot create corrective actions');
  reset role;
  perform t.as_user(S);
  insert into public.corrective_actions (record_id, property_id, description, owner_user, due_at, created_by, status)
  values (r2, P1, 'Service the blast chiller', E1, now() + interval '1 day', E2, 'closed') returning id into ca;
  perform t.ok((select status from public.corrective_actions where id = ca) = 'open' and (select created_by from public.corrective_actions where id = ca) = S,
    'corrective action starts open and creator cannot be spoofed');
  perform t.ok(t.fails('insert into public.corrective_actions (record_id,property_id,description,owner_user,due_at) values (''' || r2 || ''',''' || P1 || ''',''bad owner'',''' || X || ''',now())', '22023'),
    'action owner must belong to the property');
  reset role;
  perform t.as_user(A, 'aal2');
  update public.memberships set active = false where user_id = E1 and property_id = P1;
  reset role;
  perform t.as_user(E1);
  perform t.ok((select count(*) from public.haccp_records) = 0,
    'deactivated record creator cannot read own HACCP records');
  perform t.ok((select count(*) from public.corrective_actions) = 0,
    'deactivated action owner cannot read corrective actions');
  perform t.ok(t.fails('select public.advance_corrective_action(''' || ca || ''', ''in_progress'', '''')', '42501'),
    'deactivated action owner cannot advance corrective actions');
  reset role;
  perform t.as_user(A, 'aal2');
  update public.memberships set active = true where user_id = E1 and property_id = P1;
  reset role;
  perform t.as_user(E1);
  perform t.ok((select count(*) from public.corrective_actions) = 1, 'active action owner can see their action');
  perform public.advance_corrective_action(ca, 'in_progress');
  perform t.ok(t.fails('select public.advance_corrective_action(''' || ca || ''', ''verified'', ''self check done'')', '42501'), 'the action owner cannot verify their own action');
  perform t.ok(t.fails('select public.advance_corrective_action(''' || ca || ''', ''closed'', '''')', '22023'), 'cannot skip the verification step');
  reset role;
  perform t.as_user(S);
  perform public.advance_corrective_action(ca, 'verified', 'chiller tested at 3 C for 4 hours');
  perform t.ok(t.fails('select public.advance_corrective_action(''' || ca || ''', ''closed'', '''')', '42501'), 'a supervisor cannot close an action');
  reset role;
  perform t.as_user(F, 'aal2');
  perform public.advance_corrective_action(ca, 'closed');
  perform t.ok((select status from public.corrective_actions where id = ca) = 'closed' and (select closed_by from public.corrective_actions where id = ca) = F,
    'FSM closes a verified action');
  reset role;
  perform t.as_user(F, 'aal2');
  perform t.ok(t.fails('update public.corrective_actions set status = ''open'' where id = ''' || ca || '''', '42501'),
    'authenticated user cannot reopen a closed action outside the workflow');
  -- Test the forged GUC under the actual API role, not the database superuser.
  perform set_config('app.workflow', 'on', true);
  perform t.ok(t.fails('update public.corrective_actions set status = ''open'' where id = ''' || ca || '''', '42501'),
    'forged workflow GUC does not grant direct corrective-action UPDATE');
  perform t.ok(t.fails('delete from public.corrective_actions where id = ''' || ca || '''', '42501'),
    'forged workflow GUC does not grant direct corrective-action DELETE');
  perform set_config('app.workflow', 'off', true);
  reset role;

  -- ---------- dashboard views respect RLS
  perform t.as_user(S);
  perform t.ok((select sum(total) from public.v_record_day_summary) = 3 and (select sum(deviations) from public.v_record_day_summary) = 1, 'dashboard view: supervisor sees property totals');
  perform t.ok((select count(*) from public.v_corrective_actions_status) = 1,
    'corrective-action dashboard view: supervisor sees property action status');
  reset role;
  perform t.as_user(E2);
  perform t.ok((select coalesce(sum(total), 0) from public.v_record_day_summary) = 0, 'dashboard view: employee sees only their own (none)');
  perform t.ok((select count(*) from public.v_corrective_actions_status) = 0,
    'corrective-action dashboard view: unrelated employee sees no action status');
  reset role;

  -- ---------- owner administration
  perform t.as_user(O, 'aal2');
  insert into public.site_settings (key, value, updated_by) values ('site.title', '"Chef Ahmed Shokry"', O);
  insert into public.content_drafts (section_slug, lesson_key, lang, title, body, edited_by) values ('food-safety-haccp', 'intro', 'ar', 'مقدمة', 'نص', O);
  perform t.ok(t.n('select 1 from public.site_settings') = 1 and t.n('select 1 from public.content_drafts') = 1, 'owner (MFA) manages settings and content drafts');
  perform t.ok(t.n('select 1 from public.haccp_records') = 3, 'owner can read all records');
  perform t.ok(t.fails('delete from public.haccp_records', '42501'), 'owner cannot delete records either');
  reset role;
  perform t.as_user(A, 'aal2');
  perform t.ok(t.n('select 1 from public.site_settings') = 0 and t.fails('insert into public.site_settings (key,value) values (''x'',''1'')', '42501'), 'administrator cannot touch owner settings');
  perform t.ok(t.n('select 1 from public.content_drafts') = 0, 'administrator cannot read content drafts');
  reset role;
  perform t.as_user(E1);
  perform t.ok(t.n('select 1 from public.admin_roles') = 0 and t.n('select 1 from public.site_settings') = 0, 'employee cannot see another user''s owner role or settings');
  reset role;

  -- ---------- audit trail
  perform t.as_user(E1);
  perform t.ok(t.n('select 1 from public.audit_log') = 0, 'employee cannot read the audit log');
  reset role;
  perform t.as_user(F, 'aal2');
  perform t.ok(t.n('select 1 from public.audit_log') = 0, 'FSM cannot read the global audit log');
  perform t.ok(t.fails('select public.verify_audit_chain()', '42501'), 'FSM cannot inspect the global audit-chain integrity state');
  reset role;
  perform t.as_user(O, 'aal2');
  perform t.ok(public.verify_audit_chain() is null, 'owner verifies the global audit hash chain as intact');
  reset role;

  -- Convert the final audit row to the exact historical v1 digest in a rolled-back fixture.
  begin
    alter table public.audit_log disable trigger audit_log_no_update;
    update public.audit_log
    set hash_version = 1,
        hash = encode(sha256(convert_to(
          prev_hash || '|' || coalesce(actor::text, '') || '|' || action || '|' ||
          table_name || '|' || coalesce(row_id, '') || '|' ||
          coalesce(new_data::text, '') || '|' || coalesce(old_data::text, '') || '|' ||
          extract(epoch from at)::text, 'UTF8')), 'hex')
    where id = (select max(id) from public.audit_log);
    alter table public.audit_log enable trigger audit_log_no_update;
    perform t.as_user(O, 'aal2');
    perform t.ok(public.verify_audit_chain() is null,
      'audit verifier accepts the historical v1 hash format');
    reset role;
    raise exception 'rollback legacy audit fixture';
  exception when others then
    if sqlerrm <> 'rollback legacy audit fixture' then raise; end if;
  end;
  perform t.as_user(E1);
  perform t.ok(t.fails('select public.verify_audit_chain()', '42501'), 'employee cannot run audit verification');
  reset role;
  perform t.ok(t.fails('update public.audit_log set actor = null', '42501'), 'audit log cannot be updated');
  perform t.ok(t.fails('delete from public.audit_log', '42501'), 'audit log cannot be deleted');
  perform t.ok(t.fails('truncate public.audit_log', '42501'), 'audit log cannot be truncated');
  perform t.ok((select count(*) from public.audit_log where table_name = 'haccp_records' and action = 'UPDATE') >= 4, 'every record change was audited');
  perform t.ok((select count(*) from public.audit_log where actor = E1) > 0, 'audit rows carry the acting user');

  -- Privileged bypass tests: every integrity-relevant v2 audit field must be covered by the digest.
  begin
    alter table public.audit_log disable trigger audit_log_no_update;
    update public.audit_log set new_data = '{"forged":true}'::jsonb where id = (select max(id) from public.audit_log);
    alter table public.audit_log enable trigger audit_log_no_update;
    perform t.as_user(O, 'aal2');
    v := public.verify_audit_chain();
    reset role;
    perform t.ok(v is not null, 'audit verifier detects new_data tampering');
    raise exception 'rollback audit new_data';
  exception when others then
    if sqlerrm <> 'rollback audit new_data' then raise; end if;
  end;
  begin
    alter table public.audit_log disable trigger audit_log_no_update;
    update public.audit_log set actor_role = coalesce(actor_role, '') || ' [tampered]'
      where id = (select max(id) from public.audit_log);
    alter table public.audit_log enable trigger audit_log_no_update;
    perform t.as_user(O, 'aal2');
    v := public.verify_audit_chain();
    reset role;
    perform t.ok(v is not null, 'audit verifier detects actor_role tampering');
    raise exception 'rollback audit actor_role';
  exception when others then
    if sqlerrm <> 'rollback audit actor_role' then raise; end if;
  end;
  begin
    alter table public.audit_log disable trigger audit_log_no_update;
    update public.audit_log set property_id = gen_random_uuid()
      where id = (select max(id) from public.audit_log);
    alter table public.audit_log enable trigger audit_log_no_update;
    perform t.as_user(O, 'aal2');
    v := public.verify_audit_chain();
    reset role;
    perform t.ok(v is not null, 'audit verifier detects property_id tampering');
    raise exception 'rollback audit property_id';
  exception when others then
    if sqlerrm <> 'rollback audit property_id' then raise; end if;
  end;
  -- Outlet attribution is part of the V2 digest, not merely display metadata.
  begin
    alter table public.audit_log disable trigger audit_log_no_update;
    update public.audit_log set outlet_id = gen_random_uuid()
      where id = (select max(id) from public.audit_log where outlet_id is not null);
    alter table public.audit_log enable trigger audit_log_no_update;
    perform t.as_user(O, 'aal2');
    v := public.verify_audit_chain();
    reset role;
    perform t.ok(v is not null, 'audit verifier detects outlet_id tampering');
    raise exception 'rollback audit outlet_id';
  exception when others then
    if sqlerrm <> 'rollback audit outlet_id' then raise; end if;
  end;
  perform t.ok((select count(*) from pg_trigger where tgname = 'audit_log_no_update' and tgenabled = 'O') = 1, 'append-only trigger is enabled again after the tamper experiment');
  raise notice 'ALL CHECKS PASSED';
end $$;


-- Outlet isolation regression: two outlets under one property must remain isolated
-- for users whose memberships are outlet-scoped.
do $$
declare
  p uuid;
  o1 uuid;
  o2 uuid;
  scoped_sup uuid := '00000000-0000-0000-0000-0000000000b1';
  scoped_fsm uuid := '00000000-0000-0000-0000-0000000000b2';
  record_o2 uuid;
  ca_o2 uuid;
  d text := current_date::text;
begin
  select id into p from public.properties where name = 'Hotel One';
  select id into o1 from public.outlets where property_id = p and name = 'Main kitchen';
  insert into public.outlets (property_id, name) values (p, 'Pastry kitchen') returning id into o2;

  insert into auth.users (id, email, raw_user_meta_data) values
    (scoped_sup, 'scoped-supervisor@x', '{}'),
    (scoped_fsm, 'scoped-fsm@x', '{}');
  perform t.as_user('00000000-0000-0000-0000-0000000000a0', 'aal2');
  update public.profiles set active = true where id in (scoped_sup, scoped_fsm);
  reset role;
  insert into public.memberships (user_id, property_id, outlet_id, role) values
    (scoped_sup, p, o1, 'supervisor'),
    (scoped_fsm, p, o1, 'food_safety_manager');

  -- Property-wide employee creates a record in the sibling outlet.
  perform t.as_user('00000000-0000-0000-0000-0000000000a4');
  insert into public.haccp_records (property_id, outlet_id, record_type, record_date, data)
  values (p, o2, 'cooking_core_temperature', current_date,
    jsonb_build_object('date', d, 'station', 'Pastry', 'by', 'E1', 'result', 'Compliant / مطابق', 'reading', '75'))
  returning id into record_o2;
  reset role;

  perform t.as_user('00000000-0000-0000-0000-0000000000a3');
  insert into public.corrective_actions (record_id, property_id, description, owner_user, due_at)
  values (record_o2, p, 'Repair pastry chiller', '00000000-0000-0000-0000-0000000000a4', now() + interval '1 day')
  returning id into ca_o2;
  reset role;
  perform t.ok(exists (
    select 1 from public.audit_log
    where table_name = 'corrective_actions' and row_id = ca_o2::text
      and property_id = p
      and outlet_id = (select outlet_id from public.haccp_records where id = record_o2)
      and actor_role = 'supervisor'
  ), 'corrective-action audit rows inherit property, outlet and acting role from their source record');

  perform t.as_user(scoped_sup);
  perform t.ok(t.n('select 1 from public.outlets') = 1,
    'outlet-scoped supervisor sees only the assigned outlet');
  perform t.ok(t.n('select 1 from public.haccp_records where outlet_id = ''' || o1 || '''') = 3,
    'outlet-scoped supervisor can read records in the assigned outlet');
  perform t.ok(t.n('select 1 from public.haccp_records where id = ''' || record_o2 || '''') = 0,
    'outlet-scoped supervisor cannot read sibling-outlet records');
  perform t.ok(t.n('select 1 from public.corrective_actions') = 1,
    'outlet-scoped supervisor can read the assigned outlet corrective action');
  perform t.ok(t.n('select 1 from public.corrective_actions where id = ''' || ca_o2 || '''') = 0,
    'outlet-scoped supervisor cannot read sibling-outlet corrective actions');
  perform t.ok(t.fails('select public.advance_corrective_action(''' || ca_o2 || ''', ''in_progress'', '''')', '42501'),
    'outlet-scoped supervisor cannot advance sibling-outlet corrective actions');
  perform t.ok(t.fails('select public.review_record(''' || record_o2 || ''', ''approved'', ''review'')', '42501'),
    'outlet-scoped supervisor cannot review sibling-outlet records');
  reset role;

  perform t.as_user(scoped_fsm, 'aal2');
  perform t.ok(t.n('select 1 from public.haccp_records where outlet_id = ''' || o1 || '''') = 3,
    'outlet-scoped FSM can read records in the assigned outlet');
  perform t.ok(t.n('select 1 from public.haccp_records where id = ''' || record_o2 || '''') = 0,
    'outlet-scoped FSM cannot read sibling-outlet records');
  perform t.ok(t.n('select 1 from public.corrective_actions') = 1,
    'outlet-scoped FSM can read the assigned outlet corrective action');
  perform t.ok(t.n('select 1 from public.corrective_actions where id = ''' || ca_o2 || '''') = 0,
    'outlet-scoped FSM cannot read sibling-outlet corrective actions');
  perform t.ok(t.fails('select public.amend_record(''' || record_o2 || ''', jsonb_build_object(''date'', ''' || d || ''', ''station'', ''Pastry'', ''by'', ''E1'', ''result'', ''Compliant / مطابق'', ''reading'', ''76''), ''wrong outlet amendment'')', '42501'),
    'outlet-scoped FSM cannot amend sibling-outlet records');
  perform t.ok(t.fails('select public.advance_corrective_action(''' || ca_o2 || ''', ''in_progress'', '''')', '42501'),
    'outlet-scoped FSM cannot advance sibling-outlet corrective actions');
  perform t.ok(t.fails('select public.void_record(''' || record_o2 || ''', ''wrong outlet'')', '42501'),
    'outlet-scoped FSM cannot void sibling-outlet records');
  perform t.ok(t.fails('select public.verify_record_version_chain(''' || record_o2 || ''')', '42501'),
    'outlet-scoped FSM cannot verify sibling-outlet record history');
  reset role;
end $$;
