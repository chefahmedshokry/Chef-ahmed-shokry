-- One line per fact, sorted: what a restore must reproduce. Contains counts and names, never row values.
\pset footer off
with t as (
  select c.oid, n.nspname s, c.relname r, c.relrowsecurity, c.relforcerowsecurity, c.relkind
  from pg_class c join pg_namespace n on n.oid = c.relnamespace
  where (n.nspname in ('public', 'private') and c.relkind in ('r', 'v'))
     or (n.nspname = 'auth' and c.relname in ('users', 'mfa_factors') and c.relkind = 'r')
), roles(name) as (values ('anon'), ('authenticated'), ('service_role'))
select line from (
  select format('rows %s.%s %s', s, r, (xpath('/row/n/text()', query_to_xml(format('select count(*) n from %I.%I', s, r), false, true, '')))[1]) line
    from t where relkind = 'r'
  union all select format('rls %s.%s %s %s', s, r, relrowsecurity, relforcerowsecurity) from t where relkind = 'r' and s <> 'auth'
  union all select format('grant %s.%s %s %s', t.s, t.r, roles.name, concat_ws(',',
      case when has_table_privilege(roles.name, t.oid, 'select') then 'r' end, case when has_table_privilege(roles.name, t.oid, 'insert') then 'a' end,
      case when has_table_privilege(roles.name, t.oid, 'update') then 'w' end, case when has_table_privilege(roles.name, t.oid, 'delete') then 'd' end,
      case when has_table_privilege(roles.name, t.oid, 'truncate') then 'D' end)) from t cross join roles where t.s <> 'auth'
  union all select format('execute %s.%s(%s) %s %s', n.nspname, p.proname, pg_get_function_identity_arguments(p.oid), roles.name, has_function_privilege(roles.name, p.oid, 'execute'))
    from pg_proc p join pg_namespace n on n.oid = p.pronamespace cross join roles where n.nspname in ('public', 'private')
  union all select format('policy %s.%s %s %s %s %s %s', schemaname, tablename, policyname, cmd, permissive, coalesce(md5(qual), '-'), coalesce(md5(with_check), '-'))
    from pg_policies where schemaname in ('public', 'private')
  union all select format('trigger %s.%s %s %s', t.s, t.r, g.tgname, g.tgenabled) from t join pg_trigger g on g.tgrelid = t.oid
    where not g.tgisinternal and (t.s <> 'auth' or g.tgname = 'on_auth_user_created')
) x order by line collate "C";
