# HACCP Enterprise Platform — Backend Architecture & Acceptance Specification

**Status:** Design specification only. No backend, database, authentication, e-signature or immutable audit service is deployed by this document.

## 1. Production architecture

- Web client: bilingual responsive interface; no trusted business decision or authorization is performed in the browser.
- API: authenticated REST service; server-side validation; idempotency keys; rate limits; structured security logging.
- Database: PostgreSQL with tenant/property/outlet scoping and row-level security as defence in depth.
- Object storage: private encrypted evidence files; signed short-lived download links; malware scanning; content hashes.
- Identity: individual accounts; MFA for administrators and approvers; SSO integration optional; no shared kitchen accounts.
- Notifications: missed monitoring, out-of-limit reading, pending review, overdue corrective action, expiring calibration and recall escalation.
- Operations: encrypted backups, restore drills, monitoring, incident response, retention/legal hold, disaster recovery and documented release management.

## 2. Tenant, property and outlet hierarchy

Organisation → Property → Outlet → Kitchen/Station → Equipment / Process.

Users are assigned to one or more properties/outlets. Roles are scoped to a property or outlet. A user must not see another hotel's records merely by changing a URL or API identifier. Database row-level security must enforce tenant boundaries in addition to API authorization.

## 3. Roles and separation of duties

- Operator: create monitoring records; cannot approve own critical deviation unless an approved emergency policy explicitly permits and records dual review.
- Shift supervisor: review assigned routine logs; raise/assign corrective actions; cannot alter submitted readings.
- Food Safety / QA: verify CCP/OPRP records, approve dispositions according to delegation, investigate deviations and close actions after evidence.
- Executive Chef / Outlet Chef: view operational dashboards, assign owners and acknowledge service handovers; no silent record editing.
- Engineering: maintain equipment records and attach work orders; cannot approve food release.
- Auditor: read-only access to scoped records, versions, evidence and audit events.
- Property administrator: manage users and configuration, but no ability to erase audit events or rewrite historical readings.
- System security administrator: platform configuration; access is separately logged and not equivalent to QA approval.

## 4. Minimum relational schema

All business tables include UUID primary keys, organisation_id, property_id, created_at, created_by, updated_at, and row version where applicable. Server timestamps are authoritative.

### organisations / properties / outlets / stations
- organisations(id, legal_name, status)
- properties(id, organisation_id, name, country_code, timezone, local_authority, status)
- outlets(id, property_id, code, name, outlet_type, status)
- stations(id, outlet_id, code, name, status)

### identity and permissions
- users(id, identity_subject, display_name, status, mfa_enrolled_at)
- memberships(id, user_id, organisation_id, property_id, outlet_id, role, valid_from, valid_to)
- permission_changes(id, actor_id, target_membership_id, before_json, after_json, reason, created_at)

### controlled documents and process design
- controlled_documents(id, property_id, document_type, code, title, revision, effective_from, effective_to, status, approved_by, approved_at, file_hash)
- process_hazards(id, property_id, process_code, hazard, control_measure, classification, rationale, source_document_id)
- control_points(id, property_id, code, process_hazard_id, control_type, approved_limit_json, monitoring_method, frequency, corrective_action_sop_id, verification_sop_id, validation_reference, revision, status)
- equipment(id, property_id, outlet_id, station_id, asset_code, equipment_type, location, status)
- instruments(id, property_id, asset_code, instrument_type, serial_number, calibration_due_at, calibration_status, certificate_document_id)

### record templates and submissions
- record_templates(id, property_id, code, title, record_type, revision, schema_json, effective_from, effective_to, status, approved_by, approved_at)
- records(id, property_id, outlet_id, station_id, template_id, template_revision, record_type, record_number, business_date, shift_code, service_period, status, submitted_at, submitted_by, server_created_at, source_device_id, idempotency_key)
- record_values(id, record_id, field_code, value_json, unit_code, measured_at, instrument_id, control_point_id, lot_id)
- product_lots(id, property_id, supplier_id, supplier_lot, internal_lot, product_code, product_name, origin_country, received_at, use_by, prepared_at, opened_at, discard_at, status)
- suppliers(id, property_id, supplier_code, legal_name, approval_status, risk_rating, audit_due_at)
- deliveries(id, property_id, supplier_id, delivery_reference, invoice_reference, vehicle_check_json, received_at, received_by, decision, evidence_bundle_id)

### deviations, disposition and corrective actions
- deviations(id, property_id, record_id, control_point_id, detected_at, detected_by, actual_value_json, approved_limit_snapshot_json, affected_lot_id, affected_quantity, hold_location, immediate_control, risk_level, status)
- product_dispositions(id, deviation_id, decision, rationale, authorised_by, authorised_at, evidence_bundle_id)
- corrective_actions(id, deviation_id, description, owner_id, due_at, root_cause, preventive_action, status, completed_at, effectiveness_check, verified_by, verified_at)
- follow_up_checks(id, corrective_action_id, checked_at, checked_by, result, evidence_bundle_id)

### evidence, review and audit
- evidence_bundles(id, property_id, record_id, deviation_id, storage_key, filename, mime_type, size_bytes, sha256, uploaded_by, uploaded_at, scan_status)
- reviews(id, record_id, reviewer_id, decision, comments, signed_at, signature_method, signature_policy_version)
- amendments(id, record_id, prior_version, amended_version, reason, requested_by, reviewed_by, approved_at)
- audit_events(id, organisation_id, property_id, actor_id, event_type, entity_type, entity_id, occurred_at_server, request_id, ip_risk_metadata, before_hash, after_hash, previous_event_hash, event_hash)
- alerts(id, property_id, outlet_id, alert_type, entity_id, assigned_to, due_at, status, acknowledged_at, resolved_at)

Audit events must be append-only at the database/service level. Application roles must have no UPDATE or DELETE permission on the audit ledger. Hash chaining is tamper-evidence, not a substitute for independent backups, access control or trusted time.

## 5. API contract (illustrative)

- POST /v1/properties/{propertyId}/records — create a draft/submission using an approved template revision and idempotency key.
- POST /v1/records/{recordId}/submit — validate required fields and lock submitted version.
- POST /v1/records/{recordId}/reviews — independent review decision with authenticated actor and server timestamp.
- POST /v1/records/{recordId}/amendments — propose a linked correction; never overwrite the original.
- POST /v1/deviations/{deviationId}/dispositions — authorised hold/release/rework/return/destruction decision.
- POST /v1/deviations/{deviationId}/corrective-actions — assign action owner and due date.
- POST /v1/corrective-actions/{actionId}/verification — independent effectiveness verification.
- GET /v1/properties/{propertyId}/records — filter by date, outlet, station, record type, lot, CCP, status and user.
- GET /v1/lots/{lotId}/traceability — authorised forward/backward trace report.
- POST /v1/recalls/simulations — create mock recall exercise; record mass balance and elapsed time.
- POST /v1/evidence — upload to quarantine, scan, hash and attach to authorised record.
- GET /v1/audit-events — auditor-only scoped export.

Every endpoint validates property membership, outlet scope, role, record state and template version. Client-supplied user IDs, approval times and signature claims are never trusted.

## 6. Critical workflow rules

1. Submitted observations cannot be edited or deleted. Corrections create a linked amendment retaining the original.
2. Deviations automatically create a hold/assessment workflow; the product remains held until an authorised disposition is recorded.
3. Disposition authority follows the property's approved delegation matrix; the person who recorded the deviation is not the sole approver.
4. Corrective actions require owner, due date, root cause, preventive action and independent effectiveness verification before closure.
5. Missed scheduled monitoring is a deviation/alert, not an invisible blank.
6. Limits, frequency and sampling plans are versioned controlled data; a record stores the exact approved revision used at the time.
7. All time values store UTC plus the property's IANA timezone and display local time; daylight-saving changes must not alter historical timestamps.
8. No default universal critical limits. The approved site HACCP team defines validated limits, monitoring, actions and verification.
9. Allergy-related guest references are minimized; do not store guest medical details in general kitchen logs.
10. Employee illness information is segregated and access-restricted under local privacy and employment law.

## 7. Enterprise dashboard requirements

- Opening checklist completion by outlet and shift.
- CCP/OPRP monitoring due, completed, missed and out-of-limit.
- Pending QA reviews and aged deviations.
- Product holds, quantities, locations and release authority.
- Corrective actions by owner, due date and overdue status.
- Calibration due/expired instruments.
- Supplier approvals, delivery rejections and repeat non-conformances.
- Allergen/menu revision alerts and guest allergy order handoff exceptions.
- Cleaning schedule completion, chemical concentration failures and pre-operational release.
- Traceability/mock recall lot balance, affected outlets and response time.
- Audit readiness: missing fields, unsigned reviews, obsolete templates and evidence gaps.

## 8. Security and validation gates

- Threat model, secure coding review, dependency scanning and penetration test.
- MFA for privileged users; least privilege; session expiry and account deprovisioning.
- TLS, encryption at rest, managed secrets, key rotation and encrypted off-site backups.
- Database tenant-isolation tests and authorization tests for every API route.
- Append-only audit verification and restore-from-backup exercise.
- Evidence file type/size checks, malware scanning, access expiry and content hash verification.
- Load tests for simultaneous outlets and service peaks.
- Accessibility and Arabic/English usability testing on real iOS/Android devices and desktop browsers.
- UAT with chefs, stewards, receiving, engineering, QA, duty managers and auditors.
- Property-specific legal review and written sign-off by the HACCP team and Food Safety/QA Manager.

## 9. Launch gates

Do not call the platform production-ready until all gates pass:
1. Backend and database deployed in a controlled environment.
2. Identity, roles, tenant isolation and MFA validated.
3. Record templates and local limits formally approved and version-controlled.
4. Audit trail, amendments, review and e-signature controls independently tested.
5. Backups, retention, recovery and incident response proven.
6. Allergen, illness and guest data privacy review completed.
7. Pilot in one outlet across all shifts, followed by documented QA sign-off.
8. Rollout approval by property leadership and applicable competent authority where required.

## 12. Backup import, provenance and trust boundaries

A backup file is an untrusted data source, not proof that the source user performed or approved an action.

- Preserve the source file hash, import actor, import timestamp (server-generated in production), source filename, schema version and import batch identifier.
- Imported historical approvals, signatures, reviewer names and timestamps must never be silently promoted to verified approvals in the destination tenant.
- Mark imported records with an explicit provenance state such as `imported_unverified`; retain source workflow state separately as historical metadata.
- Require a destination-authorised reviewer to verify source evidence and approve any migration mapping before records are eligible for operational reliance.
- Do not rewrite original event timestamps as destination creation timestamps. Store source timestamps and destination import timestamps in separate fields.
- Reject malformed schemas, unknown mandatory fields, oversized files, duplicate identifiers and records that reference another tenant/property. Produce an import report with accepted, rejected and quarantined counts.
- Imported attachments must be malware-scanned, hash-checked and access-controlled before being linked to a record.
- Keep an append-only import event and per-record provenance trail. A migration must not create a backdated audit event or impersonate the original author.
- Browser-only JSON import is a convenience for prototype data portability; it is not a compliant production migration mechanism.
