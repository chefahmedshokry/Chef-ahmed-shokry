#!/usr/bin/env bash
# Starts an EMPTY local Supabase stack (Docker) for CI: PostgreSQL 17, sign-up off, TOTP on, no migrations.
set -euo pipefail
dir="${1:?work directory}"
mkdir -p "$dir"
supabase init --workdir "$dir" >/dev/null
python3 -I - "$dir/supabase/config.toml" <<'PY'
import re, sys
path = sys.argv[1]
want = {'db': {'major_version': '17'}, 'auth': {'enable_signup': 'false'},
        'auth.mfa.totp': {'enroll_enabled': 'true', 'verify_enabled': 'true'}, 'analytics': {'enabled': 'false'}}
section, done, lines = '', set(), open(path).read().split('\n')
for i, line in enumerate(lines):
    header = re.match(r'^\[(.+)\]\s*$', line)
    if header:
        section = header.group(1)
        continue
    key = re.match(r'^([a-z_]+)\s*=', line)
    if key and key.group(1) in want.get(section, {}):
        lines[i] = f'{key.group(1)} = {want[section][key.group(1)]}'
        done.add((section, key.group(1)))
missing = [f'{s}.{k}' for s, keys in want.items() for k in keys if (s, k) not in done]
if missing:
    sys.exit('config.toml settings not found: ' + ', '.join(missing))
open(path, 'w').write('\n'.join(lines))
PY
supabase start --workdir "$dir" >/dev/null
echo "local stack started"
