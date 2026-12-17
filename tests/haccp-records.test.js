'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const html = fs.readFileSync('haccp-records.html', 'utf8');
const enterpriseSpec = fs.readFileSync('docs/haccp-enterprise-backend-spec.md', 'utf8');
const checks = [
  ['bilingual HACCP title', html.includes('HACCP Records & Logbook') && html.includes('سجلات الهاسب')],
  ['receiving and temperature records', html.includes('Receiving & supplier approval') && html.includes('Chiller / freezer / cold room') && html.includes('Cooking / core temperature')],
  ['cleaning, allergen and pest records', html.includes('Cleaning / disinfection / CIP') && html.includes('Allergen matrix / guest allergy order') && html.includes('Pest control')],
  ['corrective action record type', html.includes('Corrective action / non-conformance / إجراء تصحيحي / عدم مطابقة')],
  ['deviation requires corrective action', html.includes("r.result.indexOf('Deviation')===0&&(!r.action||!r.root)")],
  ['local saving is opt-in', html.includes('haccpRecords.v2') && html.includes('hLocal')],
  ['CSV and JSON backup/import', html.includes('hCsv') && html.includes('hJson') && html.includes('hImport')],
  ['print support', html.includes('window.print()')],
  ['legal and site-specific caveat', html.includes('not a certified HACCP plan') && html.includes('does not set universal critical limits')],
  ['hotel and fine-dining operational metadata', html.includes('hOutlet') && html.includes('hStation') && html.includes('hShift') && html.includes('hService')],
  ['traceability and process references', html.includes('hSupplier') && html.includes('hLot') && html.includes('hEquipment') && html.includes('hCCP')],
  ['product hold and disposition', html.includes('hDisposition') && html.includes('hRoot') && html.includes('hPrevent')],
  ['follow-up and evidence capture', html.includes('hFollow') && html.includes('hEvidence')],
  ['accessible page landmarks and skip link', html.includes('href="#main"') && html.includes('<main id="main"') && html.includes('role="banner"')],
  ['canonical and social metadata', html.includes('rel="canonical"') && html.includes('property="og:title"')],
  ['Arabic title and direction switching', html.includes('document.documentElement.dir=lang===\'ar\'?\'rtl\':\'ltr\'') && html.includes('سجلات الهاسب | الشيف أحمد شكري')],
  ['file input accessible label', html.includes('aria-label="Backup JSON file / ملف النسخة الاحتياطية"')],
  ['record ID and creation timestamp', html.includes('recordId') && html.includes('createdAt') && html.includes('HACCP-')],
  ['review workflow is explicitly local', html.includes('Reviewed locally') && html.includes('not an authenticated signature')],
  ['void retains record with reason', html.includes('voidReason') && html.includes('Record voided with reason and retained') && !html.includes("rows=rows.filter")],
  ['search and workflow filtering', html.includes('hSearch') && html.includes('hStateFilter')],
  ['deviation requires action and root cause', html.includes('!r.action||!r.root')],
  ['CSV formula injection mitigation', html.includes('replace(/^[=+@-]/')],
  ['backup import size and row limits', html.includes('f.size>5*1024*1024') && html.includes('d.rows.length>10000')],
  ['record-type specific mandatory field validation', html.includes('function validateRecord(r)') && html.includes("required=required.concat(['item','reading','unit','limit','equipment','instrument','parameter','method','checkTime'])")],
  ['cooling records require start and final readings', html.includes("required=required.concat(['start','end'])")],
  ['allergen orders require menu, allergen, ticket and control action', html.includes("required=required.concat(['recipe','allergen','ticket','action','method'])")],
  ['local calendar date avoids UTC day-shift', html.includes('function localDate()') && html.includes("getFullYear()") && html.includes("getMonth()+1") && html.includes("getDate()")],
  ['water and ice quality records require sample and lab evidence', html.includes("required=required.concat(['area','sample','parameter','lab','result','evidence'])")],
  ['traceability and mock recall require full forward and backward traceability evidence', html.includes("required=required.concat(['item','lot','supplier','delivery','origin','transport','area','qty','expiry','disposition','action','actionOwner','actionDue','follow','evidence'])")],
  ['food complaints require ticket and follow-up evidence', html.includes("required=required.concat(['ticket','item','action','follow','evidence'])")],
  ['internal audits require owner and due date', html.includes("required=required.concat(['area','parameter','result','evidence','action','actionOwner','actionDue'])")],
  ['CCP validation requires approved authority and evidence', html.includes("required=required.concat(['ccp','parameter','limit','method','authority','evidence','follow'])")],
  ['shift handover requires assigned action owner', html.includes("required=required.concat(['shift','service','station','action','actionOwner','follow'])")],
  ['version 2 backup format', html.includes('version:2') && html.includes('haccpRecords.v2')],
  ['imported records are explicitly flagged for verification', html.includes('importedUnverified=true') && html.includes('Imported — verification required / مستورد — يتطلب التحقق')],
  ['unverified imported records cannot receive local review acknowledgement', html.includes("if(r.importedUnverified){msg('Imported record cannot be locally acknowledged before source verification.")],
  ['unverified imported records cannot be voided before source verification', html.includes("if(r.importedUnverified){msg('Unverified imported record cannot be voided before source verification.")],
  ['import cannot preserve a prior local review as trusted approval', html.includes("r.state='pending';r.reviewedAt='';r.verified=''") && html.includes('importedOriginalState')],
  ['backup import rejects duplicate record identifiers', html.includes('seenIds.has(r.id)||seenRecordIds.has(r.recordId)')],
  ['CAPA record requires root cause, owner, due date and effectiveness evidence', html.includes("if(hasAny(['corrective action / non-conformance']))required=required.concat(['area','parameter','action','root','prevent','actionOwner','actionDue','effectiveness','follow','evidence'])")],
  ['deviation requires authorised disposition and product hold traceability', html.includes("required=required.concat(['action','root','authority','actionOwner','actionDue','follow','evidence'])") && html.includes("required=required.concat(['hold'])")],
  ['enterprise recall specification covers lot transformations and mass balance', enterpriseSpec.includes('lot_transformations') && enterpriseSpec.includes('mass-balance variance') && enterpriseSpec.includes('quantity_recovered')],
  ['enterprise approvals specify signed-version integrity and separation of duties', enterpriseSpec.includes('record/version hash') && enterpriseSpec.includes('cannot approve their own critical deviation') && enterpriseSpec.includes('signature cannot be replayed')]
];
for (const [name, ok] of checks) {
  if (!ok) throw new Error('FAIL: ' + name);
  console.log('PASS: ' + name);
}
const validatorStart = html.indexOf('function validateRecord(r){');
const validatorEnd = html.indexOf("\n$('haccpForm')", validatorStart);
if (validatorStart < 0 || validatorEnd < 0) throw new Error('Could not isolate record validator');
const validatorSource = html.slice(validatorStart, validatorEnd);
const validationContext = { msg: () => {}, fieldId: k => k, $: () => ({ focus: () => {} }) };
const validateRecord = vm.runInNewContext('(' + validatorSource + ')', validationContext);
const baseRecord = { outlet:'Main kitchen', station:'Hot kitchen', by:'Operator' };
function expectValidation(name, record, expected) {
  const actual = validateRecord(record);
  if (actual !== expected) throw new Error('FAIL: behavioral validation — ' + name);
  console.log('PASS: behavioral validation — ' + name);
}
expectValidation('rejects missing common fields', {}, false);
expectValidation('accepts complete common record', baseRecord, true);
expectValidation('rejects temperature log without actual reading', {...baseRecord, type:'Cooking / core temperature'}, false);
expectValidation('accepts complete temperature log', {...baseRecord, type:'Cooking / core temperature', item:'Chicken', reading:'74', unit:'C', limit:'site approved', equipment:'Oven-1', instrument:'Probe-1', parameter:'Core temperature', method:'Probe', checkTime:'12:30'}, true);
expectValidation('rejects cooling log without start and end readings', {...baseRecord, type:'Cooling / blast chilling', item:'Soup', reading:'4', unit:'C', limit:'site approved', equipment:'Blast chiller', instrument:'Probe-1', parameter:'Cooling profile', method:'Probe', checkTime:'14:00'}, false);
expectValidation('rejects water test without lab evidence', {...baseRecord, type:'Water / ice quality', area:'Ice machine'}, false);
expectValidation('rejects mock recall without lot and disposition', {...baseRecord, type:'Traceability / mock recall'}, false);
expectValidation('accepts complete mock recall with source, destination, custody, quantity and evidence', {...baseRecord, type:'Traceability / mock recall', item:'Salmon fillet', lot:'SAL-2026-44', supplier:'Approved supplier', delivery:'GRN-4421', origin:'Norway', transport:'Chilled vehicle TR-18', area:'Cold room C2', qty:'18 kg', expiry:'2026-12-20', disposition:'Held / Quarantined / محجوز', action:'Blocked stock and notified outlets', actionOwner:'QA Manager', actionDue:'2026-12-19T15:00', follow:'2026-12-19T16:00', evidence:'Recall drill RR-04'}, true);
expectValidation('rejects internal audit without action owner and due date', {...baseRecord, type:'Internal audit / verification'}, false);
expectValidation('rejects CAPA without owner, due date and effectiveness check', {...baseRecord, type:'Corrective action / non-conformance'}, false);
expectValidation('accepts complete CAPA record with evidence and follow-up', {...baseRecord, type:'Corrective action / non-conformance', area:'Hot line', parameter:'Holding check', action:'Corrected process', root:'Equipment fault', prevent:'Preventive maintenance', actionOwner:'Supervisor', actionDue:'2026-12-19T12:00', effectiveness:'Verified next shift', follow:'2026-12-20T12:00', evidence:'WO-123'}, true);
expectValidation('rejects deviation with held product but no hold location', {...baseRecord, type:'Cooking / core temperature', item:'Chicken', lot:'LOT-1', qty:'5 kg', reading:'60', unit:'C', limit:'site approved', equipment:'Oven-1', instrument:'Probe-1', parameter:'Core temperature', method:'Probe', checkTime:'12:30', result:'Deviation / انحراف', disposition:'Held / Quarantined / محجوز', action:'Stopped service', root:'Process failure', authority:'QA Manager', actionOwner:'Chef', actionDue:'2026-12-19T12:00', follow:'2026-12-19T14:00', evidence:'Incident-1'}, false);
assert.ok(html.includes('Clear filters / مسح عوامل التصفية'), 'register action must clear filters, not delete records');
assert.ok(html.includes('Filters cleared; records were retained.'), 'filter reset must preserve all HACCP records');
assert.ok(html.includes('Previously saved local data is retained'), 'pausing device saving must not silently erase saved records');
assert.ok(html.includes("amend.dataset.action='amend'"), 'record table must expose linked correction action');
assert.ok(html.includes("if(amendingRecordId){r.amendmentOf=amendingRecordId;amendingRecordId=''}"), 'submitting a correction must append a new record linked to original');
assert.ok(html.includes("if(action==='amend')"), 'linked correction action must be handled');
assert.ok(html.includes('the original remains unchanged'), 'correction flow must preserve original record');
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
if (scripts.length !== 1) throw new Error('Expected exactly one inline application script');
new vm.Script(scripts[0][1], {filename:'haccp-records.inline.js'});
console.log('PASS: inline JavaScript syntax');
