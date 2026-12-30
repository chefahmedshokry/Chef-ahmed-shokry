# HACCP hardening: what exists, what is not verified, how it could be deployed

Branch `fix/haccp-hotel-grade`. Nothing here has been applied to any Supabase project, pushed, or deployed.

## Parts
- `haccp-records.html`: device-only logbook. Not an official record.
- `haccp-central.html`: central records through database functions only; new entries queue on the device while offline.
  Corrections, reviews, voids and corrective actions need a connection.
- `supabase/migrations/20261230000001_haccp_integrity.sql`: serialised audit chain, integrity verifier, checkpoint.
- `supabase/migrations/20261230000002_haccp_workflow.sql`: validation, versioned workflow, roles, privileges.

## Database functions
`create_record`, `amend_record`, `review_record`, `void_record` (the last three need the version the user saw),
`create_corrective_action`, `advance_corrective_action`, `set_critical_limit`, `verify_integrity`,
`export_checkpoint`, `verify_checkpoint`. A version conflict returns SQLSTATE `PT409`.
No food limits are shipped. A temperature record cannot be Compliant until a Food Safety Manager enters an approved limit with its source.

## Verification commands
    tools/test_supabase.sh                 # schema, roles, workflow, tampering, concurrency, backup and restore
    tools/test_supabase_proposals.sh       # the earlier review-only proposals against the pre-hardening schema
    tools/test_haccp_central.sh            # central page in Chromium on a real PostgreSQL (transport simulated)
    node tests/haccp-safety.e2e.js         # local logbook data safety

## Not verified
Real Supabase (Auth, PostgREST, TOTP enrolment, `postgres` role attributes), PostgreSQL 17, Node 20,
physical devices, Safari/Firefox, load beyond 16 concurrent writers, restore from a Supabase backup.

## Limits of the protection
A database owner or superuser can disable triggers and rewrite every table, including the chain head.
The verifier detects partial tampering. A full consistent rewrite is detected only by comparing with a checkpoint
kept outside the database by someone who does not administer it, and only up to the time of that checkpoint.

## Deployment steps (not performed; each needs the owner's approval)
1. Run the CI workflows on a pull request; do not merge before they pass.
2. Apply all migrations to the empty test project first. Run `verify_integrity()`. Enrol real TOTP users and repeat
   the browser scenarios of `tests/haccp-central.e2e.js` by hand, including the read-only preview behaviour.
3. Disable public sign-up, enable leaked-password protection, require TOTP for supervisors and managers.
4. Production: take a backup and a checkpoint, apply migrations, set each property's time zone and late-entry days,
   create at least two Food Safety Managers (closure and voiding deviations need a second person), enter approved limits.
5. Schedule `tools/haccp_backup.sh` (or a paid Supabase backup plan) with a copy off the database host, and
   rehearse `restore` quarterly. The free plan has no automatic backups.
6. GitHub: protect `main` (require both workflows, no force push). Turn off GitHub Pages, or accept that it serves
   the site without the security headers in `vercel.json`.
7. Rollback: restore the backup taken in step 4. The migrations have no down scripts.

## Open decisions
- Canonical domain: most pages name `chef-ahmed-shokry.vercel.app`, the HACCP pages name `www.chefahmedshokry.com`.
- `tools/gen_recipe_review.py` produces text that differs from the committed recipe review documents.
- The records page is in the sitemap but not in the library search: `tests/search.test.js` fixes the number of search entries.
