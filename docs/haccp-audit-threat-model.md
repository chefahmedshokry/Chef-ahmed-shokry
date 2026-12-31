# HACCP audit history: threat model and external anchoring design

> **Status (31 Dec 2026):** this file is a design or older description, not evidence of what works. Verified state and open items: `docs/haccp-hotel-grade.md`. External anchoring now exists as `tools/haccp_anchor.sh` (tested locally, not scheduled or connected).

Status: design for review. Nothing described in part 2 has been built, configured or connected. Prices were read on 29 December 2026 and can change.

## 1. Hash-chain threat model

### 1.1 What exists

| Chain | Scope | Written by | Checked by |
|---|---|---|---|
| `audit_log` | one chain for the whole database | trigger `audit_row()` on 11 tables, serialised by an advisory lock | `verify_audit_chain()` (owner, MFA) |
| `haccp_record_versions` | one chain per record | `append_version()` | `verify_record_version_chain(record)` (owner or food safety manager) |

Each row holds SHA-256 over the previous row's hash and the row's own fields. The hash is **not keyed**: anyone who can write to the database can compute a valid one. UPDATE, DELETE and TRUNCATE on history are blocked by triggers, which the table owner can disable.

Format 1 (older rows) omits `actor_role`, `property_id` and `outlet_id` in the audit log and `reason` in versions. Format 2 covers them. Proposal `20261229000002` seals the format 1 content inside a format 2 row.

The application `haccp-records.html` keeps its records in the browser and is not connected to these tables. None of this protects the records typed into that page.

### 1.2 What is protected, and from whom

Goal: notice that a stored record or audit entry was changed, removed or back-dated after it was written. The chain detects; it does not prevent.

| Actor / event | Can change history? | Detected by the chain today? |
|---|---|---|
| Signed-in staff through the API | No (grants, RLS, triggers) | Not needed |
| Leaked `service_role` key | Today, on a project with the old default grants: it holds write and TRUNCATE privileges, limited by the triggers. After proposal 1: read only on history | Partly: inserted rows with a valid hash are accepted |
| Edits one old row, leaves later rows | Yes, as database owner | Yes |
| Rewrites a row **and every later hash** | Yes, as database owner | **No** |
| Deletes the newest rows (tail truncation) | Yes, as database owner | **No** |
| Deletes all versions of a record, or the record | Yes, as database owner | Per-record verifier reports it only if called for that id |
| Replaces the verifier or trigger functions | Yes, as database owner | **No** |
| Inserts a plausible false row with a correct hash | Yes, as database owner | **No** |
| Changes format 1 fields not covered by the hash | Yes, as database owner | Only after proposal 2, and only for changes made after sealing |
| Restore from an older backup | Yes | **No**: the older chain is internally valid |
| Wrong data entered at the source | Yes, any recorder | No, and no hash can |

"Database owner" includes the `postgres` role, anyone with access to the Supabase dashboard or its access tokens, and the provider.

### 1.3 Other assumptions and limits

* Times come from the database server's clock. There is no independent time source.
* Hash input is delimiter-joined text, not a length-prefixed encoding. No practical collision is known to me, but I have not proven there is none.
* Verifiers walk the whole table, so their run time grows with history. Not measured on large data.

**Conclusion:** the chain is evidence against accidental or unsophisticated changes. Against the database owner it gives no assurance until a copy of the chain state is held where the database owner cannot alter it.

## 2. External anchoring design (proposal only)

### 2.1 Parts

1. **Checkpoint function** in the database (not written yet): takes a `SHARE` lock on both history tables, so no lower id can commit later, and returns:
   `project, taken_at, audit {max_id, row_count, head_hash, content_sha256}, versions {max_id, row_count, content_sha256}, definitions_sha256` (verifiers, triggers, grants).
2. **Anchor runner**, outside Supabase and Vercel, on a schedule. It signs in as a new role `haccp_anchor` whose only privilege is executing that function. It adds `previous_checkpoint_sha256`, so checkpoints form their own chain.
3. **Signature** with a key the runner can use but not read.
4. **Write-once storage** in an account separate from the database and the website.
5. **Independent verifier**: a script kept outside the database. It reads the signed checkpoints and an export of the rows and recomputes everything itself, so a replaced SQL function cannot vouch for itself.

Only hashes, ids, counts and times leave the database in a checkpoint. No record content or personal data.

### 2.2 Integrity verification

For every checkpoint, the verifier:

1. checks the signature and the link to the previous checkpoint, and that none is missing from the expected schedule;
2. recomputes `content_sha256` over rows with `id <= max_id` and compares it and the row count;
3. recomputes both chains from `GENESIS` and compares `head_hash`;
4. compares `definitions_sha256`; a change must match an approved migration.

Run it daily, alert on any mismatch or missed checkpoint, and run it once by hand every month against the oldest and newest checkpoints. Test the alert by verifying a deliberately altered copy.

Detection window: whatever is written and rewritten **between** two checkpoints is not covered. Hourly checkpoints give a window of about one hour.

### 2.3 Options

| | A. Minimal | B. Recommended | C. Extra witness for B |
|---|---|---|---|
| Signature / time | RFC 3161 timestamp from a free authority, or OpenTimestamps | AWS KMS asymmetric key | RFC 3161 or OpenTimestamps on each daily checkpoint |
| Storage | files the owner keeps in two places | S3 bucket with Object Lock, compliance mode, separate AWS account | same as B |
| Stops silent deletion of checkpoints | No | Yes, for the retention period | Yes |
| Money | none | about USD 1 per month for the key, plus small request and storage charges | free services |

Facts behind the table:

* In compliance mode a locked object version cannot be overwritten or deleted by any user, including the root user; closing the AWS account is the only early way out ([AWS](https://docs.aws.amazon.com/AmazonS3/latest/dev/object-lock.html)). Object Lock itself has no extra charge ([AWS](https://aws.amazon.com/blogs/storage/protecting-data-with-amazon-s3-object-lock/)).
* A KMS key costs USD 1 per month ([AWS](https://aws.amazon.com/kms/pricing/)). Asymmetric requests are outside the free tier; at USD 0.15 per 10,000, hourly signing (about 720 a month) costs about USD 0.01.
* S3 storage and request prices were not checked. The volume is a few kilobytes per checkpoint.
* [FreeTSA](https://freetsa.org/) offers free RFC 3161 timestamps and the [OpenTimestamps](https://opentimestamps.org/) calendars are free. Neither gives a service guarantee that I have verified, and a timestamp alone does not stop someone withholding a checkpoint.

### 2.4 Key and account ownership

* The business that owns the records owns the AWS account and the key, not a developer's personal account.
* Two named people can administer it, each with MFA. Neither should be the only administrator of the database as well; in a one-person operation this separation does not exist, and compliance mode is then the main protection.
* The runner may only sign with the key and put new objects. It cannot delete, change retention or manage the key.
* The private key never appears in the repository, Supabase, Vercel or a backup. Publish the public key and its fingerprint with the verifier and give a copy to the food safety manager or auditor.
* Change keys yearly or on any suspicion. Keep every old public key. The last checkpoint of the old key and the first of the new one reference each other.

### 2.5 Recovery

| Event | Action |
|---|---|
| Database restored from backup | Verification will report rows missing after the restore point. That is correct. Keep the old checkpoints, write a signed incident note (restore point, reason, approver), re-enter lost records as new entries marked as such, start a new checkpoint epoch |
| Mismatch with no known restore | Stop changes, export the database and logs, compare with the last good checkpoint to bound the time of the change, investigate before any repair. Never rewrite hashes |
| Signing key lost or exposed | Disable it, create a new one, record the date; earlier locked checkpoints stay as they were |
| Runner down | Alert after two missed runs; the gap widens the detection window and is recorded |
| AWS account lost | Verify from the owner's offline copy of the monthly checkpoint and public keys |

A checkpoint can prove that data was changed but **cannot restore it**. Recovery needs backups:

* Supabase keeps 7 days of daily backups on the Pro plan and offers Point-in-Time Recovery as a paid add-on ([Supabase docs](https://supabase.com/docs/guides/platform/backups)). Pro is USD 25 per month ([pricing](https://supabase.com/pricing)); PITR starts at about USD 100 per month and needs at least Small compute. The free plan has no automatic backups.
* Add an encrypted export of both history tables, stored apart from the database, on the retention period the business decides, and restore it to a test database at least yearly. These exports contain personal data, so access and deletion rules apply to them. Locked copies cannot be deleted early: decide retention before enabling it.

### 2.6 Operating cost

Money is small for option B; the real cost is attention: someone must receive the alerts, do the monthly check, run the yearly restore drill and look after two accounts. Without that person, anchoring records evidence that nobody reads.

### 2.7 Decisions needed before any build

1. Who owns the AWS account and the key, and who receives alerts?
2. Retention period for checkpoints and exports.
3. Checkpoint interval (hourly or daily).
4. Option A or B, and whether to add C.
5. Which Supabase backup level is acceptable.

### 2.8 What anchoring still would not solve

False data entered at the source; changes inside the window between two checkpoints; a compromised runner signing a wrong state from that moment on (it cannot alter earlier locked checkpoints); and collusion of everyone who controls the database, the key and the storage account.
