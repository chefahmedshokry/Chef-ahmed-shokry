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
  ['record-type specific mandatory field validation', html.includes('function validateRecord(r)') && html.includes("required=required.concat(['item','reading','unit','limit','result','equipment','instrument','parameter','method','checkTime'])")],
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
checks.push(
  ['local save returns true only after storage write succeeds', html.includes('function save(){if(!persist)return false;try{localStorage.setItem(key,JSON.stringify({version:2,rows:rows}));return true}catch(e){return false}}')],
  ['failed local-save activation resets toggle and persistence state', html.includes('if(!saved){persist=false;this.checked=false}')],
  ['new record success message depends on actual save result', html.includes("var saved=save();render();$('haccpForm').reset();msg(saved?'Record saved locally")],
  ['review success message depends on actual save result', html.includes("r.state='reviewed';var saved=save();render();msg(saved?'Local review acknowledgement saved")],
  ['void success message depends on actual save result', html.includes("r.voidedAt=stamp();var saved=save();render();msg(saved?'Record voided with reason and retained.")],
  ['import success message depends on actual save result', html.includes("rows=imported;var saved=save();render();msg(saved?'Backup imported and saved locally.")]
);
const saveStart=html.indexOf('function save(){');
const saveEnd=html.indexOf('function visibleRows(){',saveStart);
if(saveStart<0||saveEnd<0)throw new Error('Could not isolate save function');
const saveSource=html.slice(saveStart,saveEnd).trim();
function testSave(persist, shouldThrow, expected, name){
  const store={setItem(){if(shouldThrow)throw new Error('quota')}}; 
  const fn=vm.runInNewContext('('+saveSource+')',{persist,rows:[],key:'haccp',localStorage:store});
  assert.equal(fn(),expected,'save result: '+name);
  console.log('PASS: save result — '+name);
}
testSave(false,false,false,'disabled storage does not claim persistence');
testSave(true,false,true,'successful storage write');
testSave(true,true,false,'quota or storage exception');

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
expectValidation('accepts complete temperature log with a verifiable numeric limit', {...baseRecord, type:'Cooking / core temperature', item:'Chicken', reading:'74', unit:'C', limit:'≥74', result:'Compliant / مطابق', equipment:'Oven-1', instrument:'Probe-1', parameter:'Core temperature', method:'Probe', checkTime:'12:30'}, true);
expectValidation('rejects cooling log without start and end readings', {...baseRecord, type:'Cooling / blast chilling', item:'Soup', reading:'4', unit:'C', limit:'site approved', equipment:'Blast chiller', instrument:'Probe-1', parameter:'Cooling profile', method:'Probe', checkTime:'14:00'}, false);
expectValidation('rejects water test without lab evidence', {...baseRecord, type:'Water / ice quality', area:'Ice machine'}, false);
expectValidation('rejects mock recall without lot and disposition', {...baseRecord, type:'Traceability / mock recall'}, false);
expectValidation('accepts complete mock recall with source, destination, custody, quantity and evidence', {...baseRecord, type:'Traceability / mock recall', item:'Salmon fillet', lot:'SAL-2026-44', supplier:'Approved supplier', delivery:'GRN-4421', origin:'Norway', transport:'Chilled vehicle TR-18', area:'Cold room C2', qty:'18 kg', expiry:'2026-12-20', disposition:'Held / Quarantined / محجوز', action:'Blocked stock and notified outlets', actionOwner:'QA Manager', actionDue:'2026-12-19T15:00', follow:'2026-12-19T16:00', evidence:'Recall drill RR-04'}, true);
expectValidation('rejects internal audit without action owner and due date', {...baseRecord, type:'Internal audit / verification'}, false);
expectValidation('rejects CAPA without owner, due date and effectiveness check', {...baseRecord, type:'Corrective action / non-conformance'}, false);
expectValidation('accepts complete CAPA record with evidence and follow-up', {...baseRecord, type:'Corrective action / non-conformance', area:'Hot line', parameter:'Holding check', action:'Corrected process', root:'Equipment fault', prevent:'Preventive maintenance', actionOwner:'Supervisor', actionDue:'2026-12-19T12:00', effectiveness:'Verified next shift', follow:'2026-12-20T12:00', evidence:'WO-123'}, true);
expectValidation('rejects deviation with held product but no hold location', {...baseRecord, type:'Cooking / core temperature', item:'Chicken', lot:'LOT-1', qty:'5 kg', reading:'60', unit:'C', limit:'site approved', equipment:'Oven-1', instrument:'Probe-1', parameter:'Core temperature', method:'Probe', checkTime:'12:30', result:'Deviation / انحراف', disposition:'Held / Quarantined / محجوز', action:'Stopped service', root:'Process failure', authority:'QA Manager', actionOwner:'Chef', actionDue:'2026-12-19T12:00', follow:'2026-12-19T14:00', evidence:'Incident-1'}, false);
assert.ok(html.includes('Clear filters / مسح عوامل التصفية'), 'register action must clear filters, not delete records');
assert.ok(html.includes('id="hDeleteAll"') && html.includes("localStorage.removeItem(key)") && html.includes("localStorage.removeItem('chefAhmed.haccpRecords.v1')"), 'explicit local record deletion must clear current and legacy HACCP storage');
assert.ok(html.includes('pending internal review; it is not independently verified'), 'new local records must not claim independent verification');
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

// ---- P1: new record types, unit/limit checks, bilingual messages and operational scenarios ----
const msgs = [];
const ctx2 = { msg: (en, ar) => msgs.push({ en, ar }), fieldId: k => k, $: () => ({ focus: () => {} }) };
const validate2 = vm.runInNewContext('(' + validatorSource + ')', ctx2);
function check(name, record, expected, enPart) {
  msgs.length = 0;
  const actual = validate2(record);
  if (actual !== expected) throw new Error('FAIL: P1 — ' + name + ' (got ' + actual + ', ' + (msgs[0] ? msgs[0].en : 'no message') + ')');
  if (enPart && !(msgs[0] && msgs[0].en.includes(enPart))) throw new Error('FAIL: P1 — ' + name + ' message was: ' + (msgs[0] && msgs[0].en));
  console.log('PASS: P1 — ' + name);
}
const types = [...html.matchAll(/<select id="hType"[^>]*>([\s\S]*?)<\/select>/g)][0][1].match(/<option value="([^"]+)"/g).map(x => x.slice(15, -1));
assert.ok(types.length >= 38, 'expected at least 38 record types, got ' + types.length);
for (const required of ['Daily opening / closing hygiene checklist', 'Dishwasher / ware-washing temperature', 'Stock rotation FIFO / FEFO', 'Cross-contamination prevention checklist', 'Product rejection', 'Supplier evaluation', 'Product withdrawal / recall', 'Cleaning verification']) {
  assert.ok(types.some(t => t.startsWith(required) && /[\u0600-\u06FF]/.test(t)), 'missing bilingual record type: ' + required);
}
// every record type has type-specific mandatory fields (only "Other" is generic) and bilingual messages
for (const t of types) {
  msgs.length = 0;
  const ok = validate2({ ...baseRecord, type: t });
  if (t.startsWith('Other')) { assert.equal(ok, true, 'Other must only need the common fields'); continue; }
  assert.equal(ok, false, 'record type must have mandatory fields: ' + t);
  const ar = msgs[0].ar.replace(/CCP|OPRP|SOP/g, '');
  assert.ok(!/[A-Za-z]{3,}/.test(ar), 'Arabic validation message contains English labels for ' + t + ': ' + ar);
  assert.ok(/[\u0600-\u06FF]/.test(ar), 'Arabic validation message missing for ' + t);
}
console.log('PASS: P1 — all ' + types.length + ' record types enforce mandatory fields with Arabic-only labels');

const temp = { ...baseRecord, type: 'Cooking / core temperature / x', item: 'Chicken', lot: 'L1', qty: '5 kg', unit: '°C', equipment: 'Oven-1', instrument: 'Probe-1', parameter: 'Core', method: 'Probe', checkTime: '10:00', result: 'Compliant / مطابق', disposition: 'Not applicable / لا ينطبق' };
check('temperature within limit is accepted', { ...temp, reading: '75', limit: '≥74' }, true);
check('boundary: reading equal to inclusive limit passes', { ...temp, reading: '74', limit: '≥74' }, true);
check('boundary: reading equal to strict limit fails', { ...temp, reading: '5', limit: '<5' }, false, 'outside the site-approved limit');
check('Arabic-Indic digits are read', { ...temp, reading: '٧٥', limit: '>= 74' }, true);
check('range limit accepts inside', { ...temp, reading: '3', limit: '1-5' }, true);
check('range limit rejects outside when marked compliant', { ...temp, reading: '7', limit: '1–5' }, false, 'outside the site-approved limit');
check('non-numeric reading rejected', { ...temp, reading: 'warm', limit: '≥74' }, false, 'must be a number');
check('reading unit conflicting with selected unit rejected', { ...temp, reading: '165 F', limit: '≥74' }, false, 'does not match');
check('limit in another unit rejected', { ...temp, reading: '4', limit: '≤41°F' }, false, 'different temperature unit');
check('physically impossible reading rejected', { ...temp, reading: '900', limit: '≥74' }, false, 'physically possible');
check('Fahrenheit reading with Fahrenheit limit passes', { ...temp, unit: '°F', reading: '165', limit: '≥165°F' }, true);
check('free-text limit is not guessed when recorded as observation', { ...temp, reading: '60', limit: 'per approved HACCP plan', result: 'Observation / ملاحظة' }, true);
check('free-text limit cannot be marked compliant without numeric verification', { ...temp, reading: '60', limit: 'per approved HACCP plan' }, false, 'cannot be marked Compliant');

// Scenario 1: failed temperature check -> deviation workflow
const dev = { ...temp, reading: '60', limit: '≥74' };
check('failed cooking check marked compliant is blocked', dev, false, 'set Result to Deviation');
check('observation cannot bypass a failed numeric temperature limit', { ...dev, result: 'Observation / ملاحظة' }, false, 'set Result to Deviation');
check('temperature record requires explicit result', { ...temp, result: '' }, false);
const devFull = { ...dev, result: 'Deviation / انحراف', disposition: 'Discarded / إتلاف', action: 'Continued cooking not possible; batch discarded', root: 'Oven door left open', authority: 'QA Manager', actionOwner: 'Sous chef', actionDue: '2026-12-18T12:00', follow: '2026-12-18T12:00', evidence: 'Probe photo P-12' };
check('failed cooking check recorded as deviation with full corrective workflow', devFull, true);
check('deviation without root cause rejected', { ...devFull, root: '' }, false, 'root cause');
// Scenario 2: rejected delivery
const rej = { ...baseRecord, type: 'Product rejection / رفض المنتج', supplier: 'Supplier A', item: 'Chicken breast', lot: 'C-7', delivery: 'INV-991', qty: '20 kg', parameter: 'Transport temperature above site limit', disposition: 'Returned to supplier / إرجاع للمورد', authority: 'Receiving manager', evidence: 'Photo + signed return note', result: 'Deviation / انحراف' };
check('rejected delivery with full traceability is accepted if deviation workflow completed', { ...rej, action: 'Rejected at dock', root: 'Cold chain failure in transit', actionOwner: 'Purchasing', actionDue: '2026-12-19T09:00', follow: '2026-12-19T09:00' }, true);
check('rejection cannot leave disposition as not applicable', { ...rej, disposition: 'Not applicable / لا ينطبق' }, false);
// Scenario 3: cooling failure
const cool = { ...baseRecord, type: 'Cooling / blast chilling / x', item: 'Stock', unit: '°C', equipment: 'Blast chiller', instrument: 'Probe-2', parameter: 'Core', method: 'Probe', checkTime: '14:00', start: '60', end: '10', reading: '10', limit: '≤5', result: 'Compliant / مطابق' };
check('cooling failure marked compliant is blocked', cool, false, 'set Result to Deviation');
// Scenario 4: allergen incident
const all = { ...baseRecord, type: 'Allergen matrix / guest allergy order / x', recipe: 'Menu v12', allergen: 'Sesame', ticket: 'T-884', action: 'Dish remade with clean utensils', method: 'Allergen matrix check', result: 'Compliant / مطابق' };
check('allergen order requires the control action', { ...all, action: '' }, false);
check('allergen order with control action accepted', all, true);
// Scenario 5: recall and corrective action workflow
const rec = { ...baseRecord, type: 'Product withdrawal / recall / x', item: 'Salmon', lot: 'S-44', supplier: 'Supplier B', qty: '12 kg', area: 'Cold room 2', disposition: 'Held / Quarantined / محجوز', hold: 'Cold room 2 quarantine shelf', authority: 'Food Safety Manager', action: 'Withdrawn from service', actionOwner: 'Chef de cuisine', actionDue: '2026-12-18T18:00', follow: '2026-12-19T09:00', evidence: 'Supplier notice 55' };
check('product withdrawal with full record is accepted', rec, true);
check('product withdrawal without authority rejected', { ...rec, authority: '' }, false);
// New checklist types
check('opening/closing checklist requires area, shift, item, method and result', { ...baseRecord, type: 'Daily opening / closing hygiene checklist / x' }, false);
check('opening/closing checklist complete', { ...baseRecord, type: 'Daily opening / closing hygiene checklist / x', area: 'Hot line', shift: 'AM', parameter: 'Handwash station stocked', method: 'Visual', result: 'Compliant / مطابق' }, true);
check('dishwasher record complete', { ...baseRecord, type: 'Dishwasher / ware-washing temperature / x', equipment: 'DW-1', parameter: 'Final rinse', reading: '82', unit: '°C', limit: 'per manufacturer and site plan', instrument: 'Gauge-3', checkTime: '09:30', method: 'Thermolabel', result: 'Observation / ملاحظة' }, true);
check('FIFO/FEFO rotation complete', { ...baseRecord, type: 'Stock rotation FIFO / FEFO / x', area: 'Dry store', item: 'Rice', lot: 'R1', expiry: '2027-03-01', method: 'FEFO', result: 'Compliant / مطابق' }, true);
check('cross-contamination checklist complete', { ...baseRecord, type: 'Cross-contamination prevention checklist / x', area: 'Butchery', parameter: 'Colour-coded boards', method: 'Visual', result: 'Compliant / مطابق' }, true);
check('supplier evaluation complete', { ...baseRecord, type: 'Supplier evaluation / x', supplier: 'Supplier A', parameter: 'Annual audit score', result: 'Compliant / مطابق', evidence: 'Audit report A-2026', authority: 'QA Manager', follow: '2027-06-01T09:00' }, true);
check('cleaning verification complete', { ...baseRecord, type: 'Cleaning verification / x', area: 'Slicer', method: 'ATP swab', parameter: 'Surface cleanliness', reading: '45', unit: 'Other / أخرى', limit: 'per site plan', result: 'Compliant / مطابق', evidence: 'Swab ID 17' }, true);
