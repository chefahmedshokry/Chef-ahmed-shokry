-- READ ONLY. Effective privileges of the API roles on every HACCP object (includes grants inherited
-- through PUBLIC or role membership). Changes nothing. Run with psql or the Supabase SQL editor.
with roles(r) as (select rolname from pg_roles where rolname in ('anon', 'authenticated', 'service_role')),
rels(name, kind) as (
  select c.relname, c.relkind from pg_class c join pg_namespace n on n.oid = c.relnamespace
  where n.nspname = 'public' and c.relname in ('properties','outlets','profiles','memberships','record_types','haccp_records',
    'haccp_record_versions','record_reviews','corrective_actions','site_settings','content_drafts','audit_log',
    'v_record_day_summary','v_corrective_actions_status','record_no_seq','audit_log_id_seq',
    'haccp_record_versions_id_seq','record_reviews_id_seq')
)
select case when kind = 'S' then 'sequence' when kind = 'v' then 'view' else 'table' end as object_type, name, r as role,
  coalesce(string_agg(p, ',' order by p) filter (where held), '-') as privileges
from rels cross join roles cross join lateral (
  select p, case when kind = 'S' then has_sequence_privilege(r, format('public.%I', name), p)
                 else has_table_privilege(r, format('public.%I', name), p) end as held
  from unnest(case when kind = 'S' then array['SELECT','UPDATE','USAGE']
                   else array['SELECT','INSERT','UPDATE','DELETE','TRUNCATE','REFERENCES','TRIGGER']
                     || case when current_setting('server_version_num')::int >= 170000 then array['MAINTAIN'] else '{}' end end) p) x
group by 1, 2, 3
union all
select 'column grant (no table grant)', c.relname, r, p
from pg_class c join pg_namespace n on n.oid = c.relnamespace cross join roles cross join unnest(array['SELECT','INSERT','UPDATE','REFERENCES']) p
where n.nspname = 'public' and c.relname in (select name from rels where kind <> 'S')
  and has_any_column_privilege(r, c.oid, p) and not has_table_privilege(r, c.oid, p)
union all
select 'function', f.oid::regprocedure::text, r, 'EXECUTE' || case when f.prosecdef then ' (security definer)' else '' end
from pg_proc f join pg_namespace n on n.oid = f.pronamespace cross join roles
where n.nspname in ('public', 'private') and has_function_privilege(r, f.oid, 'EXECUTE') and has_schema_privilege(r, n.oid, 'USAGE')
  and not exists (select 1 from pg_depend d where d.objid = f.oid and d.deptype = 'e')
order by 1, 2, 3;
