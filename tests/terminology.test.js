// Terminology governance: no English culinary term may carry two different Arabic renderings across the library
// (see tools/check_terms.py for the rules and the documented allow-list).
const { spawnSync } = require('child_process'), assert = require('assert'), path = require('path'), test = require('node:test');
test('one Arabic rendering per English term', () => {
  const r = spawnSync('python3', ['tools/check_terms.py'], { cwd: path.resolve(__dirname, '..'), encoding: 'utf8' });
  assert.strictEqual(r.status, 0, r.stdout + r.stderr);
});
