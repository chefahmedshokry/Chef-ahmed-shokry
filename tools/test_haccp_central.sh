#!/usr/bin/env bash
# Browser test of haccp-central.html against a throw-away local PostgreSQL. Needs Node + Playwright.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
BIN="$(ls -d /usr/lib/postgresql/*/bin | sort -V | tail -1)"
W="$(mktemp -d /tmp/pg-central.XXXXXX)"; chmod 755 "$W"
as_pg() { if [ "$(id -u)" = 0 ]; then su postgres -s /bin/bash -c "$1"; else bash -c "$1"; fi; }
[ "$(id -u)" = 0 ] && chown postgres "$W"
as_pg "'$BIN/initdb' -D '$W/data' -A trust -U postgres >/dev/null && '$BIN/pg_ctl' -D '$W/data' -o \"-p 5598 -k $W -c listen_addresses=''\" -l '$W/log' -w start >/dev/null"
trap "as_pg \"'$BIN/pg_ctl' -D '$W/data' -m immediate stop >/dev/null 2>&1\" || true" EXIT
export PGHOST="$W" PGPORT=5598 PATH="$BIN:$PATH"
psql -U postgres -d postgres -qc 'create database central'
for f in "$ROOT/supabase/tests/00_stub_supabase.sql" "$ROOT"/supabase/migrations/*.sql; do psql -U postgres -d central -v ON_ERROR_STOP=1 -q -f "$f" >/dev/null; done
HACCP_PG=1 node "$ROOT/tests/${1:-haccp-central.e2e.js}"
