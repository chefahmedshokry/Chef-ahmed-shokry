'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');

const hub = fs.readFileSync('haccp-center.html', 'utf8');
const records = fs.readFileSync('haccp-records.html', 'utf8');
const home = fs.readFileSync('index.html', 'utf8');
const library = fs.readFileSync('library.html', 'utf8');
const search = fs.readFileSync('search.html', 'utf8');

const optionValues = [...records.matchAll(/<option value="([^"]+)"/g)]
  .map(match => match[1])
  .filter(value => !['Compliant / مطابق', 'Deviation / انحراف', 'Observation / ملاحظة', 'pending', 'reviewed', 'void'].includes(value));

const linkedValues = [...hub.matchAll(/href="haccp-records\.html\?type=([^"]+)"/g)]
  .map(match => decodeURIComponent(match[1]));

assert.equal(optionValues.length, 39, 'The logbook must expose exactly 39 record types');
assert.equal(new Set(optionValues).size, 39, 'Logbook record types must be unique');
assert.equal(linkedValues.length, 39, 'The centre must link all 39 record types');
assert.equal(new Set(linkedValues).size, 39, 'The centre must not duplicate record-type links');
assert.deepEqual([...linkedValues].sort(), [...optionValues].sort(), 'Every centre link must match an actual logbook option');
assert.match(records, /new URLSearchParams\(location\.search\)\.get\('type'\)/, 'The logbook must read the selected record type from the URL');
assert.match(records, /requestedType&&Array\.prototype\.some\.call\(\$\('hType'\)\.options/, 'The logbook must validate the requested type before selecting it');
assert.match(home, /href="haccp-center\.html"/, 'Homepage must link to the central HACCP centre');
assert.match(library, /href="haccp-center\.html"/, 'Library index must link to the central HACCP centre');
assert.match(search, /href="haccp-center\.html"/, 'Search navigation must link to the central HACCP centre');
for (const [name, page] of [['library index', library], ['search', search]]) {
  const link = page.match(/<a href="haccp-center\.html"[^>]*>\s*(<span lang="en"[^>]*>[^<]+<\/span>)\s*(<span lang="ar"[^>]*>[^<]+<\/span>)\s*<\/a>/);
  assert.ok(link, name + ' HACCP link needs an English and an Arabic label');
}
assert.ok(fs.existsSync('haccp-center.html') && fs.existsSync('haccp-records.html'), 'HACCP link targets must exist');
assert.match(hub, /rel="canonical" href="https:\/\/www\.chefahmedshokry\.com\/haccp-center\.html"/, 'The centre must use the primary canonical domain');
assert.match(hub, /<h1>[\s\S]*?HACCP &(?:amp;)? Food Safety Centre[\s\S]*?مركز الهاسب وسلامة الغذاء/, 'The centre must expose its bilingual main heading');
assert.match(hub, /it is not yet a centrally managed hotel record system/, 'The centre must clearly disclose the pilot logbook limitation');
assert.match(hub, /وليست بعد نظام سجلات فندقيًا مركزيًا/, 'The limitation must also be disclosed in Arabic');

console.log('PASS: 39 unique logbook record types');
console.log('PASS: all 39 centre links map to an existing logbook option');
console.log('PASS: selected record type is validated before preselection');
console.log('PASS: homepage, library and search navigation');
console.log('PASS: canonical URL, bilingual title and operational limitation');
