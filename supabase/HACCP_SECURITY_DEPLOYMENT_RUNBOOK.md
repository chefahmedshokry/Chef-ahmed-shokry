# HACCP security migration: production readiness runbook

> **Status (31 Dec 2026):** this file is a design or older description, not evidence of what works. Verified state and open items: `docs/haccp-hotel-grade.md`. It predates migrations 20261230–20261231, which change function signatures and roles.

**Status: documentation only. The migration in this branch has not been applied to production.**
This runbook does not authorize a production change. Obtain explicit approval before backup jobs that alter infrastructure, SQL execution, environment changes, or deployment.

## Scope and immutable release boundary

- Candidate migration: `20261225000001_close_haccp_security_gaps.sql`.
- Required prior HACCP migrations: `20261218000001` through `20261218000007`, plus the two `20261219` AAL2 content-write migrations where applicable.
- Apply only after confirming the live project's migration history and actual schema. Never edit or replay a migration already recorded as applied.
- The disposable PostgreSQL CI suite is not a substitute for live Supabase Auth, PostgREST, MFA/AAL2, or production-data validation.

## 1. Before scheduling a change

1. Freeze concurrent schema changes and identify the exact production project/ref.
2. Export and review the live migration history. Reconcile every applied version against the repository; stop if versions are missing, reordered, or differ from the expected schema.
3. Confirm the exact owner account and test an owner session with AAL2. Do not use a service-role key in a browser or paste secrets into chat.
4. Confirm a supported database backup or point-in-time recovery window. Create a fresh pre-change backup and verify that it is restorable to an isolated environment. A backup that has never been restored is not a proven rollback.
5. Record the current schema version, row counts for the affected HACCP tables, and the current result of the audit/version-chain checks.

## 2. Read-only data preflight

Run as an appropriately authorized database operator after confirming the prerequisite functions/tables exist.

### Outlet/property consistency

```sql
select m.id, m.user_id, m.property_id as membership_property,
       m.outlet_id, o.property_id as outlet_property
from public.memberships m
join public.outlets o on o.id = m.outlet_id
where m.outlet_id is not null
  and m.property_id <> o.property_id;
```

Expected result: **zero rows**. Any row blocks the migration. Reconcile it deliberately; do not auto-correct or delete memberships as part of this migration.

### Existing audit chain

Call the `verify_audit_chain` RPC through the application using a real authenticated owner session with AAL2. The function authorizes through `auth.uid()` and the JWT assurance claim; running it as the generic `postgres` role in the SQL editor does not prove owner identity and is not a valid substitute.

Expected result: `NULL`. A returned audit row ID blocks the migration pending investigation.

### Existing record-version chains

Call `verify_record_version_chain(record_id)` through the application using the authenticated owner session with AAL2, for every HACCP record. The owner authorization is evaluated from the caller's JWT. Do not assume a SQL-editor session carries that identity.

Expected result: every call returns `NULL`. A returned version number or any authorization/error response blocks the migration pending investigation.

### Constraint and row inventory

Capture counts and confirm that the candidate constraint names do not already exist unexpectedly:

```sql
select 'properties' as table_name, count(*) from public.properties
union all select 'outlets', count(*) from public.outlets
union all select 'profiles', count(*) from public.profiles
union all select 'memberships', count(*) from public.memberships
union all select 'haccp_records', count(*) from public.haccp_records
union all select 'haccp_record_versions', count(*) from public.haccp_record_versions
union all select 'record_reviews', count(*) from public.record_reviews
union all select 'corrective_actions', count(*) from public.corrective_actions
union all select 'audit_log', count(*) from public.audit_log;

select conrelid::regclass as table_name, conname
from pg_constraint
where conname in ('outlets_property_id_id_unique',
                  'memberships_outlet_property_fk');
```

Expected: row counts are recorded and understood. If either constraint already exists, stop and reconcile rather than blindly applying the migration.

## 3. Apply gate

Do not proceed unless all are true:

- Live migration history matches the expected prerequisite sequence.
- Outlet/property preflight returns zero rows.
- Audit-chain verification returns NULL.
- Every record-version chain verifies.
- Backup restore has been tested in isolation.
- Owner AAL2 and a separate non-owner test account are available.
- The complete branch diff and production execution plan have explicit approval.

The candidate migration is transactional. Execute it exactly once using the approved database change process. Do not combine it with unrelated migrations or application deployment.

## 4. Post-change validation

After the migration, and before reconnecting application traffic:

1. Confirm the migration transaction completed and both new constraints exist.
2. Confirm `hash_version` exists on `audit_log` and `haccp_record_versions`; existing rows remain version 1 and newly written rows are version 2.
3. Re-run global audit-chain verification and every record-version-chain verification.
4. Verify that the 11 expected audit triggers exist.
5. Verify the private profile helper has the intended schema usage and execute grants: authenticated can evaluate it for RLS, anon cannot use the schema or function.
6. Test with separate accounts: owner with AAL2; property-wide admin with AAL2; outlet-scoped admin with AAL2; FSM with AAL2; supervisor; employee; inactive profile; user with two properties; and users in sibling outlets.
7. Confirm no cross-property/outlet profile or HACCP record disclosure; disabled profiles are hidden from colleagues; administrators retain only their intended membership-management visibility.
8. Confirm a rejected or failed validation leaves no partial migration state.
9. Capture post-change row counts, migration history, CI run, and test evidence.

Do not treat a green local PostgreSQL test as proof of successful live Auth/MFA integration.

## 5. Recovery and rollback

This migration changes hash format for new audit/version rows while retaining historical V1 verification. A simple reverse SQL migration is **not** a safe rollback once V2 rows have been written.

- If the migration fails before commit, confirm the transaction rolled back and re-run read-only preflight.
- If the migration commits but application validation fails before new production writes, stop traffic and assess restoration from the verified pre-change backup/PITR.
- If V2 audit/version rows have been written, do not drop columns, replace verifiers with V1-only code, or manually rewrite hashes. Preserve evidence and use a reviewed forward-fix, or restore the complete database to the agreed recovery point.
- A database restore may affect data written after the recovery point. Record this explicitly and obtain owner approval before restoring.
- Re-run the complete post-change validation after any recovery.

## 6. Current verification boundary

The clean-main branch's disposable PostgreSQL regression workflow passed on commit `954c166180dcfff0f391a5b94772750ddf487781` (GitHub Actions run #133, run ID `52161708715`). The job completed successfully; its test log reported 180 PASS and 0 FAIL/ERROR.

This validates the repository's disposable PostgreSQL test harness only. It does not prove live Supabase Auth, PostgREST exposed-schema configuration, MFA/AAL2, or production-data compatibility.

No production migration, production data mutation, deployment, or external project setting change is performed by this runbook.
