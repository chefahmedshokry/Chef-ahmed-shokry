-- READ-ONLY owner model reconciliation diagnostic.
-- Run in Supabase SQL Editor only to inspect; this script makes no changes.
-- It deliberately reports schema and role labels without assuming admin_roles column types.

select table_name, column_name, data_type, udt_name
from information_schema.columns
where table_schema = 'public'
  and table_name in ('admin_roles', 'owners')
order by table_name, ordinal_position;

-- Existing admin_roles rows (role/user_id are read through JSON to avoid type assumptions).
select
  to_jsonb(ar) ->> 'user_id' as user_id,
  to_jsonb(ar) ->> 'role' as role_value,
  to_jsonb(ar) as row_data
from public.admin_roles ar
order by 1 nulls last;

-- Rows already represented in the HACCP owner table.
select
  o.user_id,
  exists (
    select 1
    from public.admin_roles ar
    where to_jsonb(ar) ->> 'user_id' = o.user_id::text
      and lower(coalesce(to_jsonb(ar) ->> 'role', '')) = 'owner'
  ) as also_marked_owner_in_admin_roles
from public.owners o
order by o.created_at;
