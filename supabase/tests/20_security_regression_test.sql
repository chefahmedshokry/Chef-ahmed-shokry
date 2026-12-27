-- Security regression checks for HACCP hardening.
-- Run only in the disposable local Supabase/PostgreSQL test environment after all HACCP migrations.
-- These catalog checks do not replace behavioural RLS/workflow tests in 10_rls_workflow_test.sql.
\set ON_ERROR_STOP on

create schema if not exists regression;
create or replace function regression.assert_true(p_ok boolean, p_label text)
returns void language plpgsql as $$
begin
  if p_ok is not true then raise exception 'FAIL: %', p_label; end if;
  raise notice 'PASS: %', p_label;
end $$;

do $$
begin
  -- Internal SECURITY DEFINER / trigger routines must not be callable by API roles.
  perform regression.assert_true(not has_function_privilege('anon',
    'public.append_version(uuid,integer,jsonb,uuid,text)', 'EXECUTE'),
    'anon cannot execute append_version');
  perform regression.assert_true(not has_function_privilege('authenticated',
    'public.append_version(uuid,integer,jsonb,uuid,text)', 'EXECUTE'),
    'authenticated cannot execute append_version');
  perform regression.assert_true(not has_function_privilege('anon',
    'public.next_record_no()', 'EXECUTE'),
    'anon cannot consume record numbers');
  perform regression.assert_true(not has_function_privilege('authenticated',
    'public.next_record_no()', 'EXECUTE'),
    'authenticated cannot consume record numbers');
  perform regression.assert_true(not has_function_privilege('anon',
    'public.records_before_insert()', 'EXECUTE'),
    'anon cannot invoke insert trigger routine directly');
  perform regression.assert_true(not has_function_privilege('authenticated',
    'public.records_before_insert()', 'EXECUTE'),
    'authenticated cannot invoke insert trigger routine directly');
  perform regression.assert_true(not has_function_privilege('anon',
    'public.verify_audit_chain()', 'EXECUTE'),
    'anon cannot verify global audit chain');
  perform regression.assert_true(has_function_privilege('authenticated',
    'public.verify_audit_chain()', 'EXECUTE'),
    'authenticated may call owner-gated audit verifier');
  perform regression.assert_true(has_function_privilege('authenticated',
    'public.verify_record_version_chain(uuid)', 'EXECUTE'),
    'authenticated may call role-gated record-version verifier');

  perform regression.assert_true(exists (
    select 1 from information_schema.columns
    where table_schema = 'public' and table_name = 'haccp_record_versions' and column_name = 'hash_version'
  ), 'record-version rows carry an explicit hash format version');
  perform regression.assert_true(exists (
    select 1 from information_schema.columns
    where table_schema = 'public' and table_name = 'audit_log' and column_name = 'hash_version'
  ), 'audit rows carry an explicit hash format version');
  perform regression.assert_true(exists (
    select 1 from information_schema.columns
    where table_schema = 'public' and table_name = 'audit_log' and column_name = 'outlet_id'
  ), 'audit rows preserve outlet-level context for new entries');
  perform regression.assert_true(exists (
    select 1 from pg_constraint
    where conrelid = 'public.memberships'::regclass
      and conname = 'memberships_outlet_property_fk'
  ), 'membership outlet must belong to its declared property');
  perform regression.assert_true(exists (
    select 1 from pg_trigger
    where tgrelid = 'public.memberships'::regclass
      and tgname = 'memberships_guard_trg' and not tgisinternal
  ), 'membership grantor is guarded by a database trigger');

  -- The profile visibility helper must not be exposed as a public PostgREST RPC.
  perform regression.assert_true(to_regprocedure('public.can_view_colleague_profile(uuid)') is null,
    'profile visibility helper is absent from the public RPC schema');
  perform regression.assert_true(to_regprocedure('private.can_view_colleague_profile(uuid)') is not null,
    'profile visibility helper exists in the private schema for RLS use');
  perform regression.assert_true(not has_function_privilege('anon',
    'private.can_view_colleague_profile(uuid)', 'EXECUTE'),
    'anon cannot execute the private profile visibility helper');
  perform regression.assert_true(has_function_privilege('authenticated',
    'private.can_view_colleague_profile(uuid)', 'EXECUTE'),
    'authenticated RLS evaluation can execute the private profile visibility helper');
  perform regression.assert_true(not has_schema_privilege('anon', 'private', 'USAGE'),
    'anon cannot access the private helper schema');

  -- RLS policies are permissive by default (OR-combined). Ensure no second
  -- UPDATE policy can silently widen access beyond self/global-owner edits.
  perform regression.assert_true((
    select count(*) = 1 and bool_and(
      p.polname = 'profiles_update'
      and p.polpermissive
      and p.polroles = array[(select oid from pg_roles where rolname = 'authenticated')]::oid[]
    )
    from pg_policy p
    where p.polrelid = 'public.profiles'::regclass and p.polcmd = 'w'
  ), 'profiles has exactly one permissive UPDATE policy, granted only to authenticated');

  -- Dashboard views must execute as caller so underlying table RLS is applied.
  perform regression.assert_true(exists (
    select 1 from pg_class where oid = 'public.v_record_day_summary'::regclass
      and relkind = 'v' and reloptions @> array['security_invoker=true']
  ), 'daily summary view is SECURITY INVOKER');
  perform regression.assert_true(exists (
    select 1 from pg_class where oid = 'public.v_corrective_actions_status'::regclass
      and relkind = 'v' and reloptions @> array['security_invoker=true']
  ), 'corrective-action status view is SECURITY INVOKER');
  perform regression.assert_true(
    has_table_privilege('authenticated', 'public.v_record_day_summary', 'SELECT')
    and has_table_privilege('authenticated', 'public.v_corrective_actions_status', 'SELECT'),
    'authenticated has SELECT on both dashboard views');
  perform regression.assert_true(
    not has_table_privilege('anon', 'public.v_record_day_summary', 'SELECT')
    and not has_table_privilege('anon', 'public.v_corrective_actions_status', 'SELECT'),
    'anon has no SELECT grant on dashboard views');

  -- Dashboard views must execute as caller so underlying table RLS is applied.
  perform regression.assert_true(exists (
    select 1 from pg_class where oid = 'public.v_record_day_summary'::regclass
      and relkind = 'v' and reloptions @> array['security_invoker=true']
  ), 'daily summary view is SECURITY INVOKER');
  perform regression.assert_true(exists (
    select 1 from pg_class where oid = 'public.v_corrective_actions_status'::regclass
      and relkind = 'v' and reloptions @> array['security_invoker=true']
  ), 'corrective-action status view is SECURITY INVOKER');
  perform regression.assert_true(
    has_table_privilege('authenticated', 'public.v_record_day_summary', 'SELECT')
    and has_table_privilege('authenticated', 'public.v_corrective_actions_status', 'SELECT'),
    'authenticated has SELECT on both dashboard views');
  perform regression.assert_true(
    not has_table_privilege('anon', 'public.v_record_day_summary', 'SELECT')
    and not has_table_privilege('anon', 'public.v_corrective_actions_status', 'SELECT'),
    'anon has no SELECT grant on dashboard views');

  -- shares_property is not used by current policies and must not be exposed
  -- as a membership-relationship oracle through PostgREST.
  perform regression.assert_true(not has_function_privilege('anon',
    'public.shares_property(uuid)', 'EXECUTE'),
    'anon cannot call the unused shares_property helper');
  perform regression.assert_true(not has_function_privilege('authenticated',
    'public.shares_property(uuid)', 'EXECUTE'),
    'authenticated cannot probe whether arbitrary users share a property');

  -- Internal record validator is callable only from privileged trigger/workflow code.
  perform regression.assert_true(not has_function_privilege('anon',
    'public.check_record_data(jsonb,date)', 'EXECUTE'),
    'anon cannot call the internal record validator');
  perform regression.assert_true(not has_function_privilege('authenticated',
    'public.check_record_data(jsonb,date)', 'EXECUTE'),
    'authenticated cannot call the internal record validator as a public RPC');

  -- Workflow API functions are authenticated-only, never PUBLIC/anon.
  perform regression.assert_true(not has_function_privilege('anon',
    'public.review_record(uuid,public.review_decision,text)', 'EXECUTE'),
    'anon cannot invoke review workflow');
  perform regression.assert_true(has_function_privilege('authenticated',
    'public.review_record(uuid,public.review_decision,text)', 'EXECUTE'),
    'authenticated can invoke role-checked review workflow');

  -- The HACCP migration must not remove access grants from the pre-existing knowledge library.
  perform regression.assert_true(has_table_privilege('anon',
    'public.knowledge_articles', 'SELECT'),
    'anon retains published-article SELECT grant (RLS still filters rows)');
  perform regression.assert_true(has_table_privilege('authenticated',
    'public.knowledge_articles', 'SELECT'),
    'authenticated retains article SELECT grant');
  perform regression.assert_true(has_table_privilege('authenticated',
    'public.knowledge_articles', 'INSERT,UPDATE,DELETE'),
    'authenticated retains article mutation grants (RLS still restricts to owner)');
  perform regression.assert_true(has_table_privilege('authenticated',
    'public.knowledge_categories', 'SELECT'),
    'authenticated retains category SELECT grant');
  perform regression.assert_true(has_table_privilege('authenticated',
    'public.admin_roles', 'SELECT'),
    'authenticated retains admin_roles SELECT grant');

  -- The test fixture must preserve the inspected site admin_roles contract exactly.
  perform regression.assert_true(exists (
    select 1 from pg_class
    where oid = 'public.admin_roles'::regclass
      and relrowsecurity and not relforcerowsecurity
  ), 'admin_roles has RLS enabled but not forced');
  perform regression.assert_true(exists (
    select 1 from information_schema.columns
    where table_schema = 'public' and table_name = 'admin_roles'
      and column_name = 'created_at' and is_nullable = 'NO'
  ), 'admin_roles created_at is NOT NULL');
  perform regression.assert_true(exists (
    select 1 from pg_constraint
    where conrelid = 'public.admin_roles'::regclass and contype = 'f'
      and confrelid = 'auth.users'::regclass and confdeltype = 'c'
  ), 'admin_roles user_id cascades to auth.users');
  perform regression.assert_true(exists (
    select 1 from pg_constraint
    where conrelid = 'public.admin_roles'::regclass and contype = 'c'
      and pg_get_constraintdef(oid) like '%owner%' and pg_get_constraintdef(oid) like '%admin%'
  ), 'admin_roles role CHECK permits only owner/admin values');
  perform regression.assert_true(exists (
    select 1 from pg_policy
    where polrelid = 'public.admin_roles'::regclass
      and polname = 'Users can read their own role'
      and polcmd = 'r'
  ), 'admin_roles retains its self-read SELECT policy');
  perform regression.assert_true(
    not has_table_privilege('authenticated', 'public.admin_roles', 'INSERT')
    and not has_table_privilege('authenticated', 'public.admin_roles', 'UPDATE')
    and not has_table_privilege('authenticated', 'public.admin_roles', 'DELETE'),
    'authenticated has no admin_roles mutation grants');

  perform regression.assert_true(not has_sequence_privilege('anon',
    'public.record_no_seq', 'USAGE'),
    'anon cannot consume HACCP sequence');
  perform regression.assert_true(not has_sequence_privilege('authenticated',
    'public.record_no_seq', 'USAGE'),
    'authenticated cannot consume HACCP sequence');

  -- Exact effective table ACL matrix for every HACCP-owned table.
  -- RLS does not replace GRANT checks: callers must not have unplanned direct
  -- mutation privileges even when a current policy would filter their rows.
  perform regression.assert_true((
    with expected(table_name, privilege, allowed) as (values
      ('properties','SELECT',true),('properties','INSERT',true),('properties','UPDATE',true),
      ('outlets','SELECT',true),('outlets','INSERT',true),('outlets','UPDATE',true),
      ('profiles','SELECT',true),('profiles','UPDATE',true),
      ('memberships','SELECT',true),('memberships','INSERT',true),('memberships','UPDATE',true),
      ('record_types','SELECT',true),('record_types','INSERT',true),('record_types','UPDATE',true),
      ('haccp_records','SELECT',true),('haccp_records','INSERT',true),
      ('haccp_record_versions','SELECT',true),
      ('record_reviews','SELECT',true),
      ('corrective_actions','SELECT',true),('corrective_actions','INSERT',true),
      ('site_settings','SELECT',true),('site_settings','INSERT',true),('site_settings','UPDATE',true),
      ('content_drafts','SELECT',true),('content_drafts','INSERT',true),
      ('content_drafts','UPDATE',true),('content_drafts','DELETE',true),
      ('audit_log','SELECT',true)
    ), all_privileges(privilege) as (values
      ('SELECT'),('INSERT'),('UPDATE'),('DELETE'),('TRUNCATE'),('REFERENCES'),('TRIGGER')
    ), matrix as (
      select t.table_name, p.privilege,
        coalesce(e.allowed, false) as expected_allowed
      from unnest(array[
        'properties','outlets','profiles','memberships','record_types','haccp_records',
        'haccp_record_versions','record_reviews','corrective_actions','site_settings',
        'content_drafts','audit_log'
      ]) t(table_name)
      cross join all_privileges p
      left join expected e using (table_name, privilege)
    )
    select bool_and(
      has_table_privilege('anon', format('public.%I', table_name), privilege) = false
      and has_table_privilege('authenticated', format('public.%I', table_name), privilege)
          = expected_allowed
    )
    from matrix
  ), 'anon and authenticated have only the explicitly intended effective privileges on all 12 HACCP tables');

  -- End-user API roles must not be able to bypass insert policies via sequences.
  perform regression.assert_true((
    select bool_and(
      not has_sequence_privilege('anon', c.oid, 'USAGE')
      and not has_sequence_privilege('anon', c.oid, 'SELECT')
      and not has_sequence_privilege('anon', c.oid, 'UPDATE')
      and not has_sequence_privilege('authenticated', c.oid, 'USAGE')
      and not has_sequence_privilege('authenticated', c.oid, 'SELECT')
      and not has_sequence_privilege('authenticated', c.oid, 'UPDATE')
    )
    from pg_class c
    join pg_namespace n on n.oid = c.relnamespace
    where n.nspname = 'public' and c.relkind = 'S'
  ), 'anon and authenticated have no direct privileges on public sequences');

  -- No SECURITY DEFINER routine in the exposed public schema may be executable
  -- by anon (including privileges inherited from PUBLIC).
  perform regression.assert_true(not exists (
    select 1
    from pg_proc p
    join pg_namespace n on n.oid = p.pronamespace
    where n.nspname = 'public'
      and p.prosecdef
      and has_function_privilege('anon', p.oid, 'EXECUTE')
  ), 'anon cannot execute any SECURITY DEFINER function in the exposed public schema');

  -- Every table in the original audit scope must retain its row-level audit trigger.
  perform regression.assert_true((
    select count(*) = 11
    from (values
      ('properties'), ('outlets'), ('profiles'), ('memberships'), ('record_types'),
      ('haccp_records'), ('haccp_record_versions'), ('record_reviews'),
      ('corrective_actions'), ('site_settings'), ('content_drafts')
    ) expected(table_name)
    join pg_class c on c.relname = expected.table_name
    join pg_namespace n on n.oid = c.relnamespace and n.nspname = 'public'
    join pg_trigger t on t.tgrelid = c.oid
      and t.tgname = expected.table_name || '_audit'
      and not t.tgisinternal
  ), 'all 11 audited HACCP tables retain their audit triggers');

  -- Every SECURITY DEFINER routine introduced or replaced by the hardening migration
  -- must pin an empty search_path to prevent object-shadowing attacks.
  perform regression.assert_true((
    select count(*) = 6
    from pg_proc p
    join pg_namespace n on n.oid = p.pronamespace
    where (n.nspname, p.proname) in (
      ('public', 'profiles_guard'),
      ('public', 'append_version'),
      ('public', 'audit_row'),
      ('public', 'verify_audit_chain'),
      ('public', 'verify_record_version_chain'),
      ('private', 'can_view_colleague_profile')
    )
      and p.prosecdef
      and p.proconfig @> array['search_path=""']::text[]
  ), 'all six hardened SECURITY DEFINER functions pin an empty search_path');

  -- Full HACCP SECURITY DEFINER inventory: every exposed/privileged routine pins
  -- an empty search_path. This prevents future function additions from escaping review.
  perform regression.assert_true((
    select count(*) = 23
      and bool_and(p.prosecdef and p.proconfig @> array['search_path=""']::text[])
    from unnest(array[
      'public.aal2()',
      'public.is_owner()',
      'public.has_role(uuid,public.app_role[])',
      'public.has_role_for_outlet(uuid,uuid,public.app_role[])',
      'public.is_member(uuid)',
      'public.shares_property(uuid)',
      'public.audit_row()',
      'public.verify_audit_chain()',
      'public.handle_new_user()',
      'public.profiles_guard()',
      'public.next_record_no()',
      'public.records_before_insert()',
      'public.append_version(uuid,integer,jsonb,uuid,text)',
      'public.records_after_insert()',
      'public.ca_before_insert()',
      'public._can_see_property_admin(uuid)',
      'public.amend_record(uuid,jsonb,text)',
      'public.review_record(uuid,public.review_decision,text)',
      'public.void_record(uuid,text)',
      'public.advance_corrective_action(uuid,public.action_status,text)',
      'public.verify_record_version_chain(uuid)',
      'public.has_role_for_record(uuid,public.app_role[])',
      'private.can_view_colleague_profile(uuid)'
    ]) signatures(signature)
    join pg_proc p on p.oid = to_regprocedure(signatures.signature)
  ), 'all 23 HACCP SECURITY DEFINER routines pin an empty search_path');

  -- Trigger-only routines must not be callable as PostgREST RPC endpoints.
  perform regression.assert_true((
    select bool_and(
      not has_function_privilege('anon', signature, 'EXECUTE')
      and not has_function_privilege('authenticated', signature, 'EXECUTE')
    )
    from unnest(array[
      'public.forbid_change()',
      'public.require_workflow()',
      'public.audit_row()',
      'public.handle_new_user()',
      'public.profiles_guard()',
      'public.records_before_insert()',
      'public.records_after_insert()',
      'public.ca_before_insert()',
      'public.memberships_guard()',
      'public.append_version(uuid,integer,jsonb,uuid,text)',
      'public.next_record_no()'
    ]) signatures(signature)
  ), 'all trigger-only HACCP routines are denied to API roles');

  -- The four workflow entry points are authenticated-only and must not be PUBLIC/anon.
  perform regression.assert_true((
    select bool_and(
      has_function_privilege('authenticated', signature, 'EXECUTE')
      and not has_function_privilege('anon', signature, 'EXECUTE')
    )
    from unnest(array[
      'public.amend_record(uuid,jsonb,text)',
      'public.review_record(uuid,public.review_decision,text)',
      'public.void_record(uuid,text)',
      'public.advance_corrective_action(uuid,public.action_status,text)'
    ]) signatures(signature)
  ), 'all four workflow RPCs are authenticated-only');

end $$;

drop schema regression cascade;
