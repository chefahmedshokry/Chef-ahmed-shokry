-- Hourly deletion of expired LinkedIn data. Run after 20261221000001_linkedin_oauth.sql.
-- Only rows whose expiry time has passed are deleted. The job holds no token values.
-- Rollback: select cron.unschedule('linkedin-purge-expired');
begin;

do $migration$
begin
  if exists (select 1 from pg_available_extensions where name = 'pg_cron') then
    create extension if not exists pg_cron with schema pg_catalog;
  end if;
  -- Local test databases have no pg_cron. On Supabase, confirm the job with: select * from cron.job;
  if to_regnamespace('cron') is null then
    raise warning 'pg_cron is not available: the LinkedIn purge job was NOT scheduled';
    return;
  end if;
  -- Scheduling the same name again replaces the job, so this migration can be re-run.
  perform cron.schedule('linkedin-purge-expired', '17 * * * *', $job$
    delete from public.linkedin_oauth_states where expires_at < now();
    delete from public.linkedin_tokens where expires_at < now();
  $job$);
end
$migration$;

commit;
