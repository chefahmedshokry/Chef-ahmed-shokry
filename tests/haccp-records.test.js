'use strict';
const fs = require('node:fs');
const vm = require('node:vm');
const html = fs.readFileSync('haccp-records.html', 'utf8');
const checks = [
  ['bilingual HACCP title', html.includes('HACCP Records & Logbook') && html.includes('سجلات الهاسب')],
  ['receiving and temperature records', html.includes('Receiving / الاستلام') && html.includes('Chiller & freezer') && html.includes('Cooking / الطهي')],
  ['cleaning, allergen and pest records', html.includes('Cleaning & sanitising') && html.includes('Allergen control') && html.includes('Pest control')],
  ['corrective action record type', html.includes('Corrective action / إجراء تصحيحي')],
  ['deviation requires corrective action', html.includes("r.result.indexOf('Deviation')===0&&!r.action")],
  ['local saving is opt-in', html.includes('haccpRecords.v1') && html.includes('hLocal')],
  ['CSV and JSON backup/import', html.includes('hCsv') && html.includes('hJson') && html.includes('hImport')],
  ['print support', html.includes('window.print()')],
  ['legal and site-specific caveat', html.includes('not a certified HACCP plan') && html.includes('does not set universal critical limits')]
];
for (const [name, ok] of checks) {
  if (!ok) throw new Error('FAIL: ' + name);
  console.log('PASS: ' + name);
}
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
if (scripts.length !== 1) throw new Error('Expected exactly one inline application script');
new vm.Script(scripts[0][1], {filename:'haccp-records.inline.js'});
console.log('PASS: inline JavaScript syntax');
