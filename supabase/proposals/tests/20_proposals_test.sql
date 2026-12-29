-- TEST ONLY. Runs after history written before (run 1) and after (run 2) hash format 2.
\set ON_ERROR_STOP on
create function t.ok(cond boolean, name text) returns void language plpgsql as $$
begin
  if cond is not true then raise exception 'FAIL: %', name; end if;
  raise notice 'PASS: %', name;
end $$;
create function t.ctx(key text) returns uuid language sql as $$ select v::uuid from t.ctx where k = key $$;
create function t.login(uid uuid, aal text) returns void language plpgsql as $$
begin perform set_config('request.jwt.claims', json_build_object('sub', uid, 'role', 'authenticated', 'aal', aal)::text, true); end $$;
create function t.denied(stmt text) returns boolean language plpgsql as $$
begin execute stmt; return false; exception when insufficient_privilege then return true; end $$;
create function t.fails_format(p uuid) returns boolean language plpgsql as $$
begin
  perform public.amend_record(p, (select data || '{"time":"8:45"}' from public.haccp_records where id = p), 'time corrected');
  return false;
exception when invalid_parameter_value then return sqlerrm like 'field time must be a time%'; end $$;
-- runs a tamper statement, reads a checker, then undoes the tampering
create function t.probe(tamper text, checker text) returns text language plpgsql as $$
declare result text;
begin
  begin
    execute 'alter table public.audit_log disable trigger user';
    execute 'alter table public.haccp_record_versions disable trigger user';
    execute tamper;
    execute 'select coalesce((' || checker || ')::text, ''intact'')' into result;
    raise exception 'undo';
  exception when others then
    if sqlerrm <> 'undo' then raise; end if;
  end;
  return result;
end $$;
grant execute on all functions in schema t to authenticated, service_role;
-- real Supabase lets service_role use the auth helpers; the plain stub does not
grant usage on schema auth to service_role;
grant execute on all functions in schema auth to service_role;

-- ---------- service_role
do $$
declare
  tbl text; priv text;
begin
  foreach tbl in array array['audit_log', 'haccp_record_versions', 'record_reviews', 'haccp_records', 'corrective_actions'] loop
    foreach priv in array array['INSERT', 'UPDATE', 'DELETE', 'TRUNCATE', 'TRIGGER', 'REFERENCES'] loop
      if has_table_privilege('service_role', 'public.' || tbl, priv) then raise exception 'FAIL: service_role has % on %', priv, tbl; end if;
    end loop;
  end loop;
  perform t.ok(true, 'service_role cannot write history, records or corrective actions');
  perform t.ok(not exists (select 1 from pg_class c join pg_namespace n on n.oid = c.relnamespace
    where n.nspname = 'public' and c.relkind = 'r' and c.relname in ('properties','outlets','profiles','memberships','record_types','haccp_records',
      'haccp_record_versions','record_reviews','corrective_actions','site_settings','content_drafts','audit_log')
      and has_table_privilege('service_role', c.oid, 'TRUNCATE')), 'service_role cannot truncate any HACCP table');
  perform t.ok(not exists (select 1 from unnest(array['record_no_seq','audit_log_id_seq','haccp_record_versions_id_seq','record_reviews_id_seq']) s,
    unnest(array['USAGE','SELECT','UPDATE']) p where has_sequence_privilege('service_role', 'public.' || s, p)), 'service_role holds no HACCP sequence privilege');
  perform t.ok(not has_function_privilege('service_role', 'public.append_version(uuid,integer,jsonb,uuid,text)', 'EXECUTE')
    and not has_function_privilege('service_role', 'public.verify_audit_chain()', 'EXECUTE')
    and not has_function_privilege('service_role', 'public.next_record_no()', 'EXECUTE'), 'service_role cannot call internal functions');
  set local role service_role;
  perform t.ok(t.denied('truncate public.audit_log'), 'service_role: TRUNCATE audit_log is denied in practice');
  perform t.ok(t.denied('delete from public.haccp_record_versions'), 'service_role: DELETE of history is denied in practice');
  reset role;
end $$;
-- Master-data writes that an older project already allows must keep working.
select has_table_privilege('service_role', 'public.properties', 'INSERT') as old_grants \gset
\if :old_grants
do $$
declare p uuid;
begin
  set local role service_role;
  insert into public.properties (name, country_code) values ('Admin script', 'EG') returning id into p;
  insert into public.memberships (user_id, property_id, role) values ('00000000-0000-0000-0000-0000000000a4', p, 'supervisor');
  update public.profiles set full_name = 'Renamed' where id = '00000000-0000-0000-0000-0000000000a4';
  reset role;
  perform t.ok(true, 'service_role master-data administration still works on an older project');
end $$;
\endif

-- ---------- history seal
do $$
declare
  O uuid := '00000000-0000-0000-0000-0000000000a0';
  r1 uuid := t.ctx('record1'); r2 uuid := t.ctx('record2');
  forge text;
begin
  perform t.login(O, 'aal2');
  perform t.ok((select count(*) from public.audit_log where hash_version = 1) > 0
    and (select count(*) from public.audit_log where hash_version = 2 and action <> 'SEAL') > 0, 'fixture holds both hash formats');
  perform t.ok((select count(*) from public.audit_log where action = 'SEAL') = 1, 'exactly one seal, even after re-applying');
  perform t.ok(public.verify_audit_chain() is null, 'legitimate old and new audit history verifies');
  perform t.ok(public.verify_record_version_chain(r1) is null, 'legitimate format 1 record history verifies');
  perform t.ok(public.verify_record_version_chain(r2) is null, 'legitimate format 2 record history verifies');

  forge := $f$insert into public.audit_log (at, actor, actor_role, action, table_name, row_id, new_data, prev_hash, hash, hash_version)
    select x.at, null, 'owner', 'INSERT', 'haccp_records', 'forged', '{}'::jsonb, l.hash,
      encode(sha256(convert_to(l.hash || '||INSERT|haccp_records|forged|{}||' || extract(epoch from x.at)::text, 'UTF8')), 'hex'), 1
    from (select hash from public.audit_log order by id desc limit 1) l, (select now() as at) x$f$;
  perform t.ok(t.probe(forge, 'public.verify_audit_chain()') <> 'intact', 'a correctly hashed format 1 audit row added later is rejected');
  perform t.ok(t.probe($q$update public.audit_log set actor_role = 'x' where id = (select min(id) from public.audit_log where hash_version = 1)$q$,
    'public.verify_audit_chain()') <> 'intact', 'changing actor_role of an old row is detected');
  perform t.ok(t.probe($q$update public.audit_log set property_id = gen_random_uuid() where id = (select min(id) from public.audit_log where hash_version = 1)$q$,
    'public.verify_audit_chain()') <> 'intact', 'changing property_id of an old row is detected');
  perform t.ok(t.probe(format($q$update public.haccp_record_versions set reason = 'rewritten reason' where record_id = %L and version = 1$q$, r1),
    'public.verify_audit_chain()') <> 'intact', 'changing the reason of an old record version is detected');

  forge := format($f$insert into public.haccp_record_versions (record_id, version, data, changed_by, changed_at, reason, prev_hash, hash, hash_version)
    select v.record_id, v.version + 1, v.data, v.changed_by, x.at, 'forged reason', v.hash,
      encode(sha256(convert_to(v.hash || '|' || v.record_id::text || '|' || (v.version + 1)::text || '|' || v.data::text || '|' ||
        v.changed_by::text || '|' || extract(epoch from x.at)::text, 'UTF8')), 'hex'), 1
    from public.haccp_record_versions v, (select now() as at) x where v.record_id = %L order by v.version desc limit 1$f$, r2);
  perform t.ok(t.probe(forge, format('public.verify_record_version_chain(%L)', r2)) <> 'intact', 'a format 1 record version added later is rejected');
  -- a food safety manager only has the per-record verifier: it must catch the same things by itself
  perform t.ok(t.probe(format($q$update public.haccp_record_versions set reason = 'rewritten reason' where record_id = %L and version = 1$q$, r1),
    format('public.verify_record_version_chain(%L)', r1)) <> 'intact', 'record verifier: a rewritten old reason is detected');
  forge := format($f$insert into public.haccp_record_versions (id, record_id, version, data, changed_by, changed_at, reason, prev_hash, hash, hash_version)
    overriding system value select 0, v.record_id, v.version + 1, v.data, v.changed_by, x.at, 'forged reason', v.hash,
      encode(sha256(convert_to(v.hash || '|' || v.record_id::text || '|' || (v.version + 1)::text || '|' || v.data::text || '|' ||
        v.changed_by::text || '|' || extract(epoch from x.at)::text, 'UTF8')), 'hex'), 1
    from public.haccp_record_versions v, (select now() as at) x where v.record_id = %L order by v.version desc limit 1$f$, r2);
  perform t.ok(t.probe(forge, format('public.verify_record_version_chain(%L)', r2)) <> 'intact', 'record verifier: a format 1 row with a low id is rejected');
  perform t.ok(t.probe($q$delete from public.audit_log where action = 'SEAL'$q$, 'public.verify_audit_chain()') = '0', 'a removed seal is reported (0)');
  perform t.ok(public.verify_audit_chain() is null, 'chain is intact again after the experiments');
end $$;

-- ---------- future times
do $$
declare
  E uuid := '00000000-0000-0000-0000-0000000000a4';
  O uuid := '00000000-0000-0000-0000-0000000000a0';
  P uuid := t.ctx('property2'); OUT1 uuid := t.ctx('outlet2'); r uuid := t.ctx('record2');
  dubai uuid; dubai_out uuid;
  cairo_now timestamp := now() at time zone 'Africa/Cairo';
  dubai_now timestamp := now() at time zone 'Asia/Dubai';

  procedure_stmt text;
begin
  insert into public.properties (name, country_code, timezone) values ('Dubai', 'AE', 'Asia/Dubai') returning id into dubai;
  insert into public.outlets (property_id, name) values (dubai, 'Kitchen') returning id into dubai_out;
  insert into public.memberships (user_id, property_id, role) values (E, dubai, 'employee');
  create function t.rec(p uuid, o uuid, at timestamp, extra jsonb default '{}') returns text language sql as $f$
    select format('insert into public.haccp_records (property_id, outlet_id, record_type, record_date, data) values (%L, %L, %L, %L, %L)',
      p, o, (select code from public.record_types order by code limit 1), at::date,
      jsonb_build_object('date', at::date::text, 'station', 'Hot', 'by', 'E', 'time', to_char(at, 'HH24:MI')) || extra) $f$;
  create function t.rejected(stmt text) returns boolean language plpgsql as $f$
  begin execute stmt; return false;
  exception when invalid_parameter_value then
    if sqlerrm not like '%cannot be in the future' then raise; end if;
    return true; end $f$;
  grant execute on all functions in schema t to authenticated;

  perform t.login(E, 'aal1');
  set local role authenticated;
  execute t.rec(P, OUT1, cairo_now - interval '1 minute');
  perform t.ok(true, 'a time just before now is accepted');
  execute t.rec(dubai, dubai_out, dubai_now - interval '1 minute');
  perform t.ok(true, 'Dubai property: current Dubai time is accepted');
  perform t.ok(t.rejected(t.rec(P, OUT1, cairo_now + interval '90 minutes')), 'Cairo property: 90 minutes ahead is rejected');
  perform t.ok(t.rejected(t.rec(dubai, dubai_out, dubai_now + interval '90 minutes')), 'Dubai property: 90 minutes ahead is rejected');
  perform t.ok(t.rejected(t.rec(P, OUT1, cairo_now + interval '1 day')), 'tomorrow''s record is rejected');
  perform t.ok(t.rejected(format('insert into public.haccp_records (property_id, outlet_id, record_type, record_date, data) values (%L, %L, %L, %L, %L)',
    P, OUT1, (select code from public.record_types order by code limit 1), (cairo_now + interval '1 day')::date,
    jsonb_build_object('date', (cairo_now + interval '1 day')::date::text, 'station', 'Hot', 'by', 'E'))),
    'tomorrow''s record date is rejected even without any time field');
  perform t.ok(t.rejected(t.rec(P, OUT1, cairo_now - interval '1 day', jsonb_build_object('checkTime', '00:00',
    'prepared', to_char(cairo_now + interval '1 day', 'YYYY-MM-DD"T"HH24:MI')))), 'future preparation time is rejected');
  execute t.rec(P, OUT1, cairo_now - interval '1 day', jsonb_build_object('expiry', (cairo_now + interval '3 days')::date::text,
    'actionDue', (cairo_now + interval '3 days')::date::text));
  perform t.ok(true, 'planned future dates (expiry, action due) are still accepted');
  reset role;

  -- the creator amends their own record
  set local role authenticated;
  perform t.ok(t.rejected(format('select public.amend_record(%L, %L, %L)', r,
    jsonb_build_object('date', (select record_date::text from public.haccp_records where id = r), 'station', 'Hot', 'by', 'E',
      'prepared', to_char(cairo_now + interval '1 day', 'YYYY-MM-DD"T"HH24:MI')), 'future value')), 'an amendment cannot add a future time');
  perform public.amend_record(t.ctx('legacy_time2'), (select data || '{"station":"Cold"}' from public.haccp_records where id = t.ctx('legacy_time2')), 'station corrected');
  perform t.ok(true, 'an old-format time that is not changed does not block an amendment');
  perform t.ok(t.fails_format(t.ctx('legacy_time2')), 'changing it requires the current format');
  reset role;
  perform t.login(O, 'aal2');
  set local role authenticated;
  insert into public.properties (name, country_code, created_at) values ('Backdated', 'EG', '2000-01-01');
  perform t.ok((select created_at > now() - interval '1 minute' from public.properties where name = 'Backdated'), 'created_at sent by a client is replaced');
  reset role;

  perform t.ok(public.local_horizon('2026-10-29 21:30+00', 'Africa/Cairo') >= timestamp '2026-10-29 23:59', 'repeated clock-change hour is not treated as future');
  perform t.ok(public.local_horizon('2026-06-01 10:00+00', 'Asia/Dubai') = timestamp '2026-06-01 14:05', 'ordinary day: now plus 5 minutes in local time');
end $$;
\echo ALL CHECKS PASSED (proposals)
