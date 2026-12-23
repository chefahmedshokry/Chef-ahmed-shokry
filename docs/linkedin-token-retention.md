# LinkedIn data retention

Expired LinkedIn data is deleted by an hourly Supabase Cron (`pg_cron`) job, `linkedin-purge-expired`.
**Status: written and tested locally. Not run in production. Scheduled execution is not yet verified.**

- An access token is deleted once `expires_at` has passed; a sign-in record once its 10 minutes pass.
- Valid rows are never touched. Refresh tokens are not stored at all.
- The job's SQL contains no token values, so `cron.job` and `cron.job_run_details` hold none.
- A paused Supabase project runs no jobs. Backups and logs kept by providers are not affected.

## Migration (needs owner approval)
In Supabase → SQL Editor, run in order, and nothing else (never `supabase db push`):
1. `supabase/migrations/20261221000001_linkedin_oauth.sql`
2. `supabase/migrations/20261222000001_linkedin_retention.sql` (installs `pg_cron` and schedules the job)

## Verify scheduled execution in Supabase
Do this **before** connecting LinkedIn. Insert test rows (they hold no real data):

```sql
insert into public.linkedin_tokens (user_id, access_token_enc, scope, expires_at)
select user_id, 'retention-test', 'retention-test', now() - interval '1 minute'
from public.admin_roles where role = 'owner'
on conflict (user_id) do nothing;

insert into public.linkedin_oauth_states (state_hash, user_id, expires_at)
select v.name, r.user_id, v.expires_at
from public.admin_roles r
cross join (values ('retention-test-expired', now() - interval '1 minute'),
                   ('retention-test-valid', now() + interval '2 days')) as v(name, expires_at)
where r.role = 'owner';
```

Wait until after the next minute 17 of the hour, without running any delete yourself. Then:

```sql
select jobname, schedule, active from cron.job where jobname = 'linkedin-purge-expired';
select d.status, d.return_message, d.start_time
from cron.job_run_details d join cron.job j using (jobid)
where j.jobname = 'linkedin-purge-expired' order by d.start_time desc limit 3;
select state_hash from public.linkedin_oauth_states;
select count(*) as test_tokens from public.linkedin_tokens where scope = 'retention-test';
```

Pass: one active job, a `succeeded` run, only `retention-test-valid` remains, and `test_tokens` is 0.
Then clean up: `delete from public.linkedin_oauth_states where state_hash = 'retention-test-valid';`
After connecting LinkedIn, check again after a later run that the real token is still there.

## After it passes: privacy policy wording
Replace these statements in `privacy-policy.html`, then set the "Last updated" date.

| Where | English | العربية |
|---|---|---|
| Authorization code bullet, after "10 minutes, and" | the encrypted record is deleted by an hourly automatic job. | ويُحذف السجل المشفّر بواسطة مهمة تلقائية تعمل كل ساعة. |
| Retention: expired tokens | An automatic job runs every hour and deletes expired access tokens, normally within about an hour of expiry. Valid tokens are not deleted by this job. | تعمل مهمة تلقائية كل ساعة وتحذف رموز الوصول المنتهية، عادةً خلال ساعة تقريباً من انتهاء صلاحيتها. ولا تحذف هذه المهمة الرموز السارية. |
| Retention: sign-in record | A sign-in security record is deleted when used. An unused one stops working after 10 minutes and is deleted by the same hourly job. | يُحذف سجل أمان الربط عند استخدامه. أما غير المستخدم فيتوقف عن العمل بعد ١٠ دقائق وتحذفه المهمة نفسها. |

## Rollback
- Stop the job: `select cron.unschedule('linkedin-purge-expired');`
- Leave `pg_cron` installed. Dropping the extension deletes every scheduled job.
- Deleted rows cannot be restored by this procedure. The owner connects again.
- To remove the whole feature: revert the merge, then
  `drop table public.linkedin_oauth_states, public.linkedin_tokens;` (deletes any stored token).
- If the job is stopped, restore the policy statement that expired tokens are not deleted automatically.
