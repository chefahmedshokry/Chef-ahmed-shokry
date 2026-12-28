'use strict';
// Guards the validation workflow itself: a test file that CI never runs protects nothing.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.resolve(__dirname, '..');
const workflow = fs.readFileSync(path.join(root, '.github/workflows/phase-2-validation.yml'), 'utf8')
  .split('\n').filter(line => !/^\s*#/.test(line)).join('\n');
const commands = workflow.split('\n').map(line => line.trim().replace(/^run:\s*/, '')).filter(line => /^node\s/.test(line));
const runs = file => commands.some(line => line.split(/\s+/).includes(file));

test('every test file is executed by the Phase 2 workflow', () => {
  const files = fs.readdirSync(path.join(root, 'tests'))
    .filter(f => /\.(test|e2e)\.js$/.test(f) || f === 'snapshot.js').map(f => 'tests/' + f);
  assert.deepEqual(files.filter(f => !runs(f)), []);
});

test('failing tests cannot be ignored', () => {
  assert.doesNotMatch(workflow, /continue-on-error/);
  assert.doesNotMatch(workflow, /\|\|/);
  assert.doesNotMatch(workflow, /set \+e/);
});

test('committed pages are checked before CI regenerates them', () => {
  const rebuild = workflow.indexOf('python tools/build.py');
  assert.ok(rebuild > 0, 'rebuild step not found');
  for (const file of ['tests/site-sync.test.js', 'tests/haccp-center.test.js']) {
    const first = workflow.indexOf(file);
    assert.ok(first > 0 && first < rebuild, file + ' must run before the rebuild');
  }
});

test('the workflow runs for pull requests and pushes to main', () => {
  assert.match(workflow, /pull_request:\s*\n\s+branches:\s*\n\s+- main/);
  assert.match(workflow, /push:\s*\n\s+branches:\s*\n\s+- main/);
});
