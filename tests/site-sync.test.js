'use strict';
// The committed pages are what gets deployed; CI rebuilds them before testing. Both must be the same,
// otherwise tests can pass or fail on pages that visitors never see. Run BEFORE `python tools/build.py`.
const assert = require('node:assert/strict');
const { execFileSync } = require('node:child_process');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const test = require('node:test');

const root = path.resolve(__dirname, '..');
const outputs = dir => [...fs.readdirSync(dir).filter(f => f.endsWith('.html')), 'sitemap.xml', 'assets/js/search-index.js'].sort();

test('tools/build.py reproduces the committed site exactly', () => {
  const copy = fs.mkdtempSync(path.join(os.tmpdir(), 'site-sync-'));
  try {
    fs.cpSync(root, copy, { recursive: true, filter: src => !['.git', 'node_modules'].includes(path.basename(src)) });
    execFileSync(process.env.PYTHON || 'python3', ['tools/build.py'], { cwd: copy, stdio: ['ignore', 'ignore', 'inherit'] });
    assert.deepEqual(outputs(copy), outputs(root), 'the build adds or removes pages');
    const stale = outputs(root).filter(f => !fs.readFileSync(path.join(root, f)).equals(fs.readFileSync(path.join(copy, f))));
    assert.deepEqual(stale, [], 'these committed files differ from the build output; change tools/*.py, rebuild and commit');
  } finally {
    fs.rmSync(copy, { recursive: true, force: true });
  }
});
