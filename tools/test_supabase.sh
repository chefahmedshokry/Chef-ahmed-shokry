#!/usr/bin/env bash
# Runs the Supabase migrations and RLS tests against a throw-away local PostgreSQL (15+).
# Needs the postgres server binaries and a user that may run them (root is not allowed by postgres).
# Usage: tools/test_supabase.sh   (as root it re-runs itself as the "postgres" OS user)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
BIN="$(ls -d /usr/lib/postgresql/*/bin | sort -V | tail -1)"
if [ "$(id -u)" = 0 ]; then
  W="$(mktemp -d /tmp/pg-test.XXXXXX)"
  chown postgres "$W"
  cp -R "$ROOT" "$W/repo"
  chmod -R a+rX "$W/repo"
  chown -R postgres "$W/repo"
  if su postgres -s /bin/bash -c "WORK=$W bash '$W/repo/tools/test_supabase.sh'"; then
    status=0
  else
    status=$?
  fi
  rm -rf -- "$W"
  exit "$status"
fi
W="${WORK:-$(mktemp -d)}"
"$BIN/initdb" -D "$W/data" -A trust >/dev/null
"$BIN/pg_ctl" -D "$W/data" -o "-p 5599 -k $W" -l "$W/log" -w start >/dev/null
trap '"$BIN/pg_ctl" -D "$W/data" -m immediate stop >/dev/null 2>&1 || true' EXIT
P="psql -h $W -p 5599 -d postgres -v ON_ERROR_STOP=1 -q"
$P -f "$ROOT/supabase/tests/00_stub_supabase.sql"
for f in "$ROOT"/supabase/migrations/*.sql; do echo "migration: $(basename "$f")"; $P -f "$f"; done
for test_file in "$ROOT/supabase/tests/10_rls_workflow_test.sql" "$ROOT/supabase/tests/20_security_regression_test.sql" "$ROOT/supabase/tests/30_content_aal2_test.sql" "$ROOT/supabase/tests/31_restrictive_aal2_write_guard_test.sql" "$ROOT/supabase/tests/40_linkedin_oauth_test.sql" "$ROOT/supabase/tests/41_linkedin_retention_test.sql"; do
  echo "test: $(basename "$test_file")"
  $P -f "$test_file" 2>&1 | grep -E "PASS|FAIL|ERROR|ALL CHECKS|SCOPE DEBUG" | sed 's/^psql:[^ ]* //; s/^NOTICE: *//'
done
