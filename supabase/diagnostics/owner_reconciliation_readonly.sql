-- READ-ONLY Supabase preflight diagnostic.
-- Safe to run in SQL Editor: SELECT statements only; makes no schema or data changes.
-- Does not assume public.owners or supabase_migrations.schema_migrations exist.

-- 1) Confirm the relevant existing objects and migration-history relation.
select
  to_regclass('public.admin_roles') as admin_roles_table,
  to_regclass('public.owners') as legacy_owners_table,
  to_regclass('supabase_migrations.schema_migrations') as cli_migration_history;

-- 2) Inspect columns only for owner-related tables that actually exist.
select table_name, column_name, data_type, udt_name
from information_schema.columns
where table_schema = 'public'
  and table_name in ('admin_roles', 'owners')
order by table_name, ordinal_position;

-- 3) Inspect the existing site owner registry without assuming column types.
select
  to_jsonb(ar) ->> 'user_id' as user_id,
  to_jsonb(ar) ->> 'role' as role_value,
  to_jsonb(ar) as row_data
from public.admin_roles ar
order by 1 nulls last;

-- 4) Inspect available migration-history schemas/tables, if any.
select table_schema, table_name
from information_schema.tables
where table_schema in ('supabase_migrations', 'supabase_internal')
  and table_name ilike '%migration%'
order by table_schema, table_name;
