# HACCP record coverage (P1), 18 Dec 2026

> **Status (31 Dec 2026):** this file is a design or older description, not evidence of what works. Verified state and open items: `docs/haccp-hotel-grade.md`.

**Read this first (30 Dec 2026):** "existing" or "New" below means the form type exists. It does not mean the check is complete, validated or compliant. Several requested records are combined into one type, there is no separate product-hold or effectiveness-review type, and no food limits are built in.

Scope: `haccp-records.html`, the browser-only prototype. It is **not** a secure record system; secure storage, login, roles and audit trail belong to the Supabase phase (P2+).
"Mandatory fields" means the browser form refuses to save the record without them (`validateRecord`, covered by `tests/haccp-records.test.js`).

| # | Requested record | Record type in the form | Status |
|---|---|---|---|
| 1 | Daily opening / closing hygiene checklist | Daily opening / closing hygiene checklist | **New in P1** |
| 2 | Receiving temperature | Receiving & supplier approval | existing |
| 3, 4 | Refrigerator and freezer temperature | Chiller / freezer / cold room (one type, unit/equipment field separates them) | existing, combined |
| 5 | Cooking temperature | Cooking / core temperature | existing |
| 6 | Cooling temperature | Cooling / blast chilling (start and final reading mandatory) | existing |
| 7 | Reheating temperature | Reheating | existing |
| 8, 9 | Hot and cold holding | Hot / cold holding & buffet (one type) | existing, combined |
| 10 | Food preparation and production | Food preparation / thawing | existing |
| 11 | Labeling and date coding | RTE date marking & shelf life | existing |
| 12 | Rotation FIFO / FEFO | Stock rotation FIFO / FEFO | **New in P1** |
| 13 | Cleaning and sanitizing schedules | Cleaning / disinfection / CIP | existing (a record log, not a scheduler) |
| 14 | Cleaning verification | Cleaning verification | **New in P1** |
| 15 | Sanitizer concentration | Sanitiser concentration / contact time | existing |
| 16 | Dishwasher temperature | Dishwasher / ware-washing temperature | **New in P1** |
| 17 | Personal hygiene inspection | Handwashing / hygiene inspection | existing |
| 18 | Staff illness reporting | Personal hygiene / illness reporting | existing |
| 19 | Pest control inspection | Pest control | existing |
| 20 | Allergen management | Allergen matrix / guest allergy order | existing |
| 21 | Cross-contamination checklist | Cross-contamination prevention checklist | **New in P1** |
| 22 | Equipment maintenance | Maintenance / breakdown | existing |
| 23 | Calibration | Probe / scale / equipment calibration | existing |
| 24, 25 | Corrective action and non-conformance | Corrective action / non-conformance (one type) | existing, combined |
| 26 | Product rejection | Product rejection | **New in P1** |
| 27 | Traceability | Traceability / mock recall | existing |
| 28 | Withdrawal and recall | Product withdrawal / recall | **New in P1** |
| 29 | Internal HACCP inspection | Internal audit / verification | existing |
| 30 | Supplier approval and evaluation | Receiving & supplier approval, plus Supplier evaluation | **New in P1** (evaluation) |
| 31 | Staff food safety training | Training / competency | existing |

Other existing types kept: sous-vide / cook-chill, raw fish, water and ice, waste and oil, glass, environmental swab, food sample, complaint, CCP validation, shift handover, other.

## Validation added in P1
- Temperature records: reading must be a number; a unit written inside the reading must match the selected unit; physically impossible values are rejected (outside -100 to 400 °C or -148 to 752 °F).
- If the site-approved limit is written in a machine-readable form (`≤ 5`, `<5`, `≥ 74`, `1-5`, with optional °C/°F), a reading outside it cannot be saved as *Compliant*; the user must choose *Deviation* and complete the corrective-action fields. A limit in a different unit is rejected.
- Free-text limits (for example "per approved HACCP plan") are **not** interpreted. The tool never invents a critical limit.
- Validation messages in Arabic now use Arabic field names (before, they listed English names). Duplicate keys in the old label table that mislabelled fields are removed.
- Product rejection and withdrawal records cannot keep disposition "Not applicable".

## Limits
- Combined types (refrigerator and freezer, hot and cold holding, corrective action and non-conformance) are kept as one type to preserve existing saved records; they are not separate registers.
- No scheduling, reminders, dashboards or role approvals: those need the backend.
- Browser storage remains editable by the user and is not an audit-proof store.
