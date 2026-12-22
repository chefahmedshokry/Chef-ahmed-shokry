-- TEST ONLY. The local database has no pg_cron, so a minimal stand-in records what the migration schedules.
-- This checks the job's SQL. It does not prove that Supabase runs it: see docs/linkedin-token-retention.md.
create schema cron;
create table cron.job (jobname text primary key, schedule text not null, command text not null);
create function cron.schedule(n text, s text, c text) returns void language sql as
  $$ insert into cron.job values (n, s, c) on conflict (jobname) do update set schedule = excluded.schedule, command = excluded.command $$;
\ir ../migrations/20261222000001_linkedin_retention.sql
\ir ../migrations/20261222000001_linkedin_retention.sql

begin;
insert into auth.users (id) values ('41000000-0000-0000-0000-000000000001'), ('41000000-0000-0000-0000-000000000002');
insert into public.linkedin_tokens (user_id, access_token_enc, scope, expires_at) values
  ('41000000-0000-0000-0000-000000000001', 'expired', 'w_member_social', now() - interval '1 minute'),
  ('41000000-0000-0000-0000-000000000002', 'valid', 'w_member_social', now() + interval '1 minute');
insert into public.linkedin_oauth_states (state_hash, user_id, expires_at) values
  ('expired', '41000000-0000-0000-0000-000000000001', now() - interval '1 minute'),
  ('valid', '41000000-0000-0000-0000-000000000001', now() + interval '1 minute');

select command from cron.job where jobname = 'linkedin-purge-expired' \gexec

do $$
begin
  if (select count(*) from cron.job) <> 1 or (select schedule from cron.job) <> '17 * * * *' then
    raise exception 'FAIL expected one hourly job';
  end if;
  if (select string_agg(access_token_enc, ',') from public.linkedin_tokens) is distinct from 'valid' then
    raise exception 'FAIL token purge';
  end if;
  if (select string_agg(state_hash, ',') from public.linkedin_oauth_states) is distinct from 'valid' then
    raise exception 'FAIL state purge';
  end if;
  raise notice 'PASS purge job removes only expired LinkedIn rows';
end $$;
rollback;
drop schema cron cascade;
