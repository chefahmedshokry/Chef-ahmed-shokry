#!/usr/bin/env bash
# Runs the Supabase migrations and tests against a throw-away local PostgreSQL (15+). Never a remote one.
#   database "baseline": migrations up to 20261225 + the original tests 10, 20, 30, 31, unchanged
#   database "hardened": every migration + tests 30, 31, 40, 41 + real concurrent sessions + backup/restore
# Test 10 and 20 call the pre-hardening signatures, so they describe the baseline only; test 40 covers the new ones.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
BIN="$(ls -d /usr/lib/postgresql/*/bin | sort -V | tail -1)"
if [ "$(id -u)" = 0 ]; then
  W="$(mktemp -d /tmp/pg-test.XXXXXX)"
  chown postgres "$W"
  cp -R "$ROOT" "$W/repo"
  chmod -R a+rX "$W/repo"
  chown -R postgres "$W/repo"
  if su postgres -s /bin/bash -c "WORK=$W bash '$W/repo/tools/test_supabase.sh'"; then status=0; else status=$?; fi
  rm -rf -- "$W"
  exit "$status"
fi
W="${WORK:-$(mktemp -d)}"
"$BIN/initdb" -D "$W/data" -A trust >/dev/null
"$BIN/pg_ctl" -D "$W/data" -o "-p 5599 -k $W -c listen_addresses=''" -l "$W/log" -w start >/dev/null
trap '"$BIN/pg_ctl" -D "$W/data" -m immediate stop >/dev/null 2>&1 || true' EXIT
export PGHOST="$W" PGPORT=5599 PATH="$BIN:$PATH"
psql -d postgres -qc 'create database baseline' -c 'create database hardened'

run() { psql -d "$1" -v ON_ERROR_STOP=1 -q -f "$2" 2>&1 | { grep -E -A3 "PASS|FAIL|ERROR|ALL CHECKS|SCOPE DEBUG|DIAG" | grep -v "^--$" || true; } | sed 's/^psql:[^ ]* //; s/^NOTICE: *//'; }
migrate() {
  run "$1" "$ROOT/supabase/tests/00_stub_supabase.sql"
  for f in "$ROOT"/supabase/migrations/*.sql; do
    n="$(basename "$f")"; [[ -n "${2:-}" && "$n" > "$2" ]] && continue
    echo "[$1] migration: $n"; run "$1" "$f"
  done
}
tests() { db="$1"; shift; for t in "$@"; do echo "[$db] test: $t"; run "$db" "$ROOT/supabase/tests/$t"; done; }

migrate baseline 20261226
tests baseline 10_rls_workflow_test.sql 20_security_regression_test.sql 30_content_aal2_test.sql 31_restrictive_aal2_write_guard_test.sql
migrate hardened
tests hardened 30_content_aal2_test.sql 31_restrictive_aal2_write_guard_test.sql 40_hardening_test.sql 41_operations_test.sql
bash "$ROOT/supabase/tests/50_concurrency.sh" hardened
bash "$ROOT/supabase/tests/60_backup_restore.sh" hardened "$W"
bash "$ROOT/supabase/tests/70_anchor_offsite.sh" hardened "$W"
