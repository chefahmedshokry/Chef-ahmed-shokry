-- TEST ONLY. Browser roles must have no access to the LinkedIn tables.
-- Supabase grants them everything on new public tables by default, which the local stub does not.
-- Recreate that state, apply the migration again, and check that it takes the access away.
grant all on table public.linkedin_oauth_states, public.linkedin_tokens to public, anon, authenticated, service_role;
\ir ../migrations/20261221000001_linkedin_oauth.sql
do $$
declare t text; r text; p text;
begin
  foreach t in array array['public.linkedin_oauth_states', 'public.linkedin_tokens'] loop
    foreach r in array array['anon', 'authenticated'] loop
      foreach p in array array['select', 'insert', 'update', 'delete', 'truncate', 'references', 'trigger'] loop
        if has_table_privilege(r, t, p) then raise exception 'FAIL % has % on %', r, p, t; end if;
      end loop;
    end loop;
    if not (select relrowsecurity from pg_class where oid = t::regclass) then raise exception 'FAIL RLS off on %', t; end if;
    if exists (select 1 from pg_policy where polrelid = t::regclass) then raise exception 'FAIL unexpected policy on %', t; end if;
    if not has_table_privilege('service_role', t, 'select') then raise exception 'FAIL service_role cannot read %', t; end if;
  end loop;
  raise notice 'PASS LinkedIn tables are server only';
end $$;
