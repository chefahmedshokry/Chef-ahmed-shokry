# Cloud testing from a phone

Status (2027-01-02): the three secret-free jobs **passed on GitHub** at commit `0c8b7e4`; the local-stack drill reported
135 verified, 0 failed, 0 not run. That is a Supabase stack in containers, **not a hosted project**: hosted staging has
not been run. Each later commit needs its own green run.

## What runs
Workflow `.github/workflows/content-aal2-regression.yml` (shown as "Content AAL2 security regression").

| Job | Needs | Covers |
|---|---|---|
| `disposable-postgres` | nothing | database suites, runner's PostgreSQL (unchanged) |
| `postgres17-regression` | nothing | database suites on PostgreSQL 17 |
| `supabase-stack` | nothing | real Auth, TOTP, PostgREST and PostgreSQL 17 in containers on the runner: old and new accounts, roles, isolation, concurrency, backup, restore, rollback |
| `supabase-staging` | 5 secrets and a disposable project | the same drill on a hosted project; restore and rollback into containers |

Node 22 and Supabase CLI 2.121.0. The browser tests are the separate "Phase 2 validation" workflow (also has Run workflow).

## Run from an iPhone (Safari, signed in to github.com)
A push of `fix/haccp-real-backend` starts the secret-free jobs by itself. To run again:
1. Open the repository, then **Actions**.
2. Tap **Content AAL2 security regression**, then **Run workflow**.
3. Under **Use workflow from** choose `fix/haccp-real-backend`; suite `local`; tap **Run workflow**.
4. Open the run. The report table is on the run's **Summary** page.
5. To download, scroll to **Artifacts** and tap `drill-report-local` (a zip; the Files app opens it).

If the button is missing, use Safari's "Request Desktop Website".

## Hosted staging (blocked until a project slot is free)
Needs a disposable project. In its dashboard: sign-ups off, TOTP on, set a database password.
Then in GitHub: Settings, Environments, New environment `haccp-staging`; under "Deployment branches" allow only
`fix/haccp-real-backend`; add these **environment secrets**:

| Secret | Where in Supabase |
|---|---|
| `HACCP_STAGING_REF` | Project Settings, General, Reference ID |
| `HACCP_STAGING_POOLER_HOST` | Connect, Session pooler, host only |
| `HACCP_STAGING_DB_PASSWORD` | the password you set |
| `HACCP_STAGING_ANON_KEY` | Project Settings, API keys (anon) |
| `HACCP_STAGING_SERVICE_ROLE_KEY` | Project Settings, API keys (service_role), **staging only** |

Run the workflow with suite `staging` and type `DISPOSABLE`. The drill refuses a database that is not empty, so a
second run needs a new empty project. Delete the two keys from GitHub when finished.

## Safety rules built in
- `tools/haccp_guard.mjs` allows only the local stack or the project in `HACCP_STAGING_REF`, and refuses the
  production and older test project refs even if named. It cannot recognise production under a new ref.
- The drill requires an empty database. Restore refuses a non-empty target.
- Only `report.md` and `report.json` are uploaded. The repository is public: **never upload a dump**.
- No job deletes, pauses or creates a Supabase project.

## Backup, restore and rollback
- `tools/haccp_hosted_backup.sh backup|restore` uses `supabase db dump`, then checks the audit checkpoint and a
  fingerprint (row counts, RLS, grants, policies, triggers).
- Rollback means restoring the backup taken before the migrations. There are no down migrations.
- **Do not restore with the plain `psql` commands alone.** In the drill, that left locked-down functions (for example
  `append_version`) executable by `anon`, because a new database grants new objects to the API roles. The script
  revokes those default grants in the target first. Seen on the local stack; not tried on a hosted project.
- For production (not decided): backups to private storage, encrypted before leaving the machine, on a schedule,
  with a drill each month. The free plan has no automatic backups. The drill here is not a backup of production.
- Not covered by a database dump: Auth settings, API keys, Storage files.
