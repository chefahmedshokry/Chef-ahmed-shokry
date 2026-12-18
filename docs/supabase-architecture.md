# HACCP platform on Supabase: architecture (design + tested schema)

Status: schema, Row Level Security and workflow functions are written and pass 72 behavioural tests on a local PostgreSQL 16 (`tools/test_supabase.sh`). Not connected to a real project. The browser logbook (`haccp-records.html`) still uses browser storage and is unchanged.

## Principles
1. The browser is not trusted. The database decides who can read or change what (RLS), and the database computes anything that matters (record number, `created_by`, status, deviation flag, hashes, timestamps).
2. Nothing is edited in place or deleted. A record changes only through `amend_record` (new version), `review_record`, `void_record`. Versions, reviews and the audit log are append-only; triggers refuse UPDATE, DELETE and TRUNCATE even for privileged users.
3. Separation of duties is enforced in code, not by convention.
4. No secrets in the repository. The browser will hold only the public project URL and anon key.

## Roles and what the database enforces
| Capability | Employee | Supervisor | Food Safety Manager | Administrator | Owner |
|---|---|---|---|---|---|
| Submit a record (own outlet) | yes | yes | yes | yes | no (read-only) |
| Read records | own only | property | property | property | all |
| Amend | own, until approved | own, until approved | any non-voided (approved ones return to review) | no | no |
| Review (approve/reject) | no | routine records, not own or last-edited | all, incl. every deviation | no | no |
| Void (with reason, record kept) | no | no | yes | no | no |
| Create corrective action | no | yes | yes | no | no |
| Verify action | no | yes, not the action owner | yes | no | no |
| Close action | no | no | yes | no | no |
| Manage users and roles of the property | no | no | no | yes (not themselves) | yes |
| Read audit log, run chain verification | no | no | property | property | all |
| Site settings, content drafts | no | no | no | no | yes |
MFA (`aal2`) is required for Food Safety Manager, Administrator and Owner. Accounts start inactive; public sign-up must be disabled.

## Tables
`properties`, `outlets`, `profiles`, `memberships` (role per property, optional outlet), `owners`, `record_types` (39 codes mirroring the logbook), `haccp_records`, `haccp_record_versions` (hash chain per record), `record_reviews`, `corrective_actions`, `site_settings`, `content_drafts`, `audit_log` (global hash chain), views `v_record_day_summary` and `v_corrective_actions_status` (security invoker, so RLS applies).
Record `data` accepts only the 54 known logbook fields, strings of at most 1200 characters, under 20 kB.

## Integrity evidence
`verify_audit_chain()` recomputes the chain and returns the first bad row id. The test suite edits an audit row with the guard disabled and confirms detection. A hash chain proves tampering happened; it does not prevent a database superuser from rewriting everything consistently, so off-platform backups and the project's own access control still matter.

## Known limitations / not done
- Not connected or tested against real Supabase; see `supabase/README.md`.
- No front end yet: authentication UI, record pages, HACCP dashboard, owner dashboard (next phases).
- Content editing: `content_drafts` stores drafts only. Publishing to the static site remains a reviewed GitHub change; there is no automatic publish.
- CSV/PDF exports from the database, scheduled alerts (expired food, overdue inspections), staff-compliance metrics and the audit-readiness indicator are not implemented.
- Outlet-scoped memberships limit writing only; supervisors, FSM and administrators read the whole property.
- Retention periods are a policy field, not legal advice, and no purge exists.
- Account creation is by invitation through the Supabase dashboard; an in-app invite flow needs a server-side function with the service key and is not built.

## Documents that need licensed or official access (for the standards work)
ISO 22000:2018, ISO/TS 22002-1 (and -2 for catering), UAE federal and Dubai/Abu Dhabi food-safety regulations, NFSA technical regulations and checklists beyond Law 1/2017 and Decision 412/2019. Until supplied, the site must not claim ISO compliance or cite their clauses.
