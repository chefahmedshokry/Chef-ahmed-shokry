# HACCP system: verified state, production dependencies, deployment plan

Branch `fix/haccp-hotel-grade`. Nothing here has been pushed, deployed or applied to any Supabase project.
This file is the authoritative status; other HACCP documents describe intentions or older states.

**Not production ready.** No part has been run against a real Supabase project.

## 1. Parts
| Part | Role |
|---|---|
| `haccp-central.html/.js` | Central records through database functions. New entries queue on the device while offline; corrections, reviews, voids and corrective actions need a connection. |
| `haccp-records.html` | Device-only logbook, opens offline. **Not an official record**: names are typed and unverified, data can be edited in the browser. |
| `supabase/migrations/` | Schema, RLS, workflow functions, hash-chained audit, auditor role. |
| `tools/haccp_backup.sh`, `haccp_offsite.sh`, `haccp_anchor.sh` | Verified backup, encrypted off-server copy and restore drill, signed external checkpoints. |

## 2. Verified locally (PostgreSQL 16, Chromium)
Database rules, RLS, roles, concurrency, integrity checks, backup/restore, anchoring and encrypted copies on one
machine; both pages in Chromium. The central page test uses a **simulated** Supabase transport.

## 3. NOT verified
Real Supabase (Auth, TOTP, PostgREST, `postgres` role under FORCE RLS), PostgreSQL 17, Node 20, GitHub Actions,
transport to a second machine, systemd scheduling on a real host, physical devices, Safari/Firefox, paper printing,
load above 16 concurrent writers, the shape of production `admin_roles`.
Commands: see section 9. The real-backend suite is `tests/supabase-real/` (**NOT RUN**).

## 4. Roles and MFA
| Role | Can | MFA |
|---|---|---|
| Employee | record; correct own unapproved records; work own corrective actions | only if the property sets `require_mfa_for_entry` |
| Supervisor | above; review non-deviations; open and verify corrective actions | review and verification |
| Food Safety Manager | review deviations and limit-flagged records; void; approve limits; close corrective actions | always |
| Administrator | outlets, employee/supervisor memberships | always |
| Auditor | read one property: records, versions, reviews, actions, its audit rows. Writes nothing; cannot hold another role there | always |
| Owner (`admin_roles`) | properties, FSM/admin/auditor roles, integrity and checkpoint functions | always |

A site needs at least two Food Safety Managers, or deviations one of them records or owns cannot be voided or closed.
If one manager records a deviation and a second corrects it, only a third can void the correction.
The account that saved a record comes from the signed-in session (the page also sends the account it believes it is, and
the database refuses a mismatch). The readable name is `profiles.full_name`, which its owner cannot change; the record
card shows the first 8 characters of the account id beside it. A queued entry typed without a confirmed
session belongs to nobody until a signed-in person claims it; it is then marked `captured: signed-out`. The claim is
that person's statement: a shared device cannot prove who typed.

Offline limits: once the session token cannot be confirmed (expired while offline), new entries have no owner and must be
claimed. A browser may still evict the queue despite the persistence request; an entry is safe only once sent.
Memberships and `require_mfa_for_entry` have no screen: the owner sets them in the database.

## 5. Food-safety content
No limits are shipped. A Food Safety Manager enters each limit with its source. Records older than the property's late-entry window (7 days by default) and up to 31 days need a reason,
are marked late and only a Food Safety Manager reviews them. Under a limit, "Compliant" needs a
reading; a check no limit covers is flagged for the manager. Record types for traceability, mock recall, product hold,
water, ice and effectiveness verification require identifying fields only; no pass mark or recovery percentage is
implied. `trace_lot(property, lot)` lists records naming a lot. It matches the typed lot text: a mistyped lot is not found.

## 6. Protection limits and threat analysis
| Threat | Control | Residual risk |
|---|---|---|
| Stolen or shared device | RLS, sessions, content hidden when signed out, explicit claim | Anyone holding an unlocked signed-in device acts as that user. Device queue is readable with developer tools. |
| Stale screen or double submit | expected version, client id, disabled Save | — |
| Self-approval, role escalation | separation of duties, owner-only privileged roles | Collusion of two accounts; one person holding two accounts. |
| Forged values | server validation, approved limits | A false but plausible reading cannot be detected. |
| API abuse with a stolen token | no direct table writes, MFA for sensitive actions | Employee entry without MFA unless the property requires it. |
| Database owner / service key / Supabase staff | hash chain, live-vs-audit comparison, anchors signed with a key held elsewhere | **The owner can disable triggers and rewrite everything.** Only history up to the last anchor kept outside their reach is detectable; entries made and removed between anchors are not. |
| Loss of the project | encrypted off-server copies | Loses everything after the last copy (up to 6 h with the sample timer). Project settings are not in the dump; whether a full dump of a Supabase database (including `auth`) restores is unproven. |
| Malicious code change | CI, branch ruleset (not yet applied) | A single owner can bypass or edit the ruleset. |
| Device lost before sync | on-device queue | Unsent entries are lost with the device or cleared browser data. |

## 7. Production dependencies (owner actions, none performed)
1. **Branch protection:** import `docs/ops/github-ruleset-main.json` (Settings → Rules → Rulesets) after the three checks
   have run once. `required_approving_review_count` is 0 because there is one maintainer; raise it with a second one.
2. **Passwords and accounts:** disable public sign-up; minimum length 12 with mixed character classes; confirm email;
   enable TOTP. Leaked-password protection is available only on the Supabase **Pro plan and above**
   (https://supabase.com/docs/guides/auth/password-security); on the free plan it stays off.
3. **GitHub Pages:** `_config.yml` keeps the central page, service worker, `supabase/` and `docs/` out of Pages. Better: turn
   Pages off if Vercel is the only intended host.
4. **Backup host:** a second machine with PostgreSQL client tools and `age`; install `docs/ops/haccp-backup.{service,timer}`;
   `/etc/haccp/backup.env` (root only): PG* connection, `HACCP_DB`, `HACCP_DEST`, `HACCP_AGE_RECIPIENT`,
   `HACCP_ANCHOR_KEY_FILE`, `HACCP_ANCHOR_LOG`. Keep the age private key off both servers. Use object lock or
   equivalent at the destination. Run `haccp_offsite.sh drill` monthly and alert on any failed unit.
5. **Canonical domain:** 23 pages point to `chef-ahmed-shokry.vercel.app`, 5 to `www.chefahmedshokry.com`. Choose one.
6. **Pull request #72** (older approach) must not be merged over this work.

## 8. Migration review and deployment order
| File | Does | Risk |
|---|---|---|
| `20261230000001_haccp_integrity` | audit head lock, history seal, verifiers | refuses to run if existing history does not verify or `admin_roles(user_id)` is not unique |
| `20261230000002_haccp_workflow` | validation, versioned functions, **drops the old review/amend/void signatures**, revokes direct writes, FORCE RLS | any client using old calls or direct inserts stops working |
| `20261231000001_auditor_role` | adds enum value | cannot be removed |
| `20261231000002_haccp_operations` | fields, types, auditor policies, MFA option, reviewer role | additive |

There are no down scripts; rollback is restoring the backup taken just before.
Order: PR with green CI → disposable Supabase project and `tests/supabase-real` → check production `admin_roles` →
backup and anchor → apply in name order → set roles and limits → deploy the site → run the manual checks.

## 9. Test commands
```
bash tools/test_supabase.sh            # database, concurrency, backup, anchors (age needed for the encrypted copy)
bash tools/test_supabase_proposals.sh
node tests/haccp-central.e2e.js        # simulated transport
node tests/haccp-safety.e2e.js
node tests/supabase-real-selftest.js   # checks the script only, against an emulator
node tests/supabase-real/run.mjs       # NOT RUN here; needs a disposable Supabase project
```
The full site checks are the steps of `.github/workflows/phase-2-validation.yml`.

## 10. Still open or limited
- Branch protection, password settings, Pages setting, backup host, domain: owner actions above.
- Water/ice and traceability/recall: separate types added; the old combined types remain for history.
- Effectiveness verification is a record that references a real corrective action; it has no schedule or reminder.
- An approved limit can be replaced (same type, outlet and parameter) but not listed or withdrawn from a screen; a limit
  entered under a mistyped parameter stays active until the owner deactivates it in the database.
- Record history shows account id prefixes, not reviewer names.
- Imported device-logbook records cannot be reviewed, corrected or voided on the device page.
- Owner integrity functions are not available to auditors (they span all properties).
