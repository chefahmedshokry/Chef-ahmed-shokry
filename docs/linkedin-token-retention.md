# Proposal: delete expired LinkedIn data automatically (not implemented)

**Retention:** delete an access token once it expires, and an unfinished sign-in record once its 10 minutes pass.
With an hourly job, both are gone within about one hour of expiry. An expired token has no further use.

**Implementation, after approval:**
1. Stop storing the refresh token. No code uses it, and keeping it would keep a usable credential after expiry.
2. Add a migration that schedules the job with Supabase Cron (`pg_cron`, available but not installed):

```sql
create extension if not exists pg_cron;
select cron.schedule('linkedin-purge-expired', '17 * * * *', $job$
  delete from public.linkedin_oauth_states where expires_at < now();
  delete from public.linkedin_tokens where expires_at < now();
$job$);
```

3. Verify on the live project: insert an expired test row, wait for a run, confirm it is gone and check `cron.job_run_details`.
4. Only then change the privacy policy.

Backups kept by the provider are not affected by this job.
