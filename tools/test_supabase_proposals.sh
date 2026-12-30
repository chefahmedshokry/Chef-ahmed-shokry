#!/usr/bin/env bash
# Tests the review-only SQL in supabase/proposals on a throw-away local PostgreSQL. Never connects anywhere else.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
BIN="$(ls -d /usr/lib/postgresql/*/bin | sort -V | tail -1)"
if [ "$(id -u)" = 0 ]; then
  W="$(mktemp -d /tmp/pg-prop.XXXXXX)"
  mkdir "$W/repo"; cp -R "$ROOT/supabase" "$ROOT/tools" "$W/repo/"; chown -R postgres "$W"
  status=0; su postgres -s /bin/bash -c "WORK='$W' bash '$W/repo/tools/test_supabase_proposals.sh'" || status=$?
  rm -rf -- "$W"; exit "$status"
fi
W="${WORK:-$(mktemp -d)}"
"$BIN/initdb" -D "$W/data" -A trust >/dev/null
"$BIN/pg_ctl" -D "$W/data" -o "-p 5598 -k $W -c listen_addresses=" -l "$W/log" -w start >/dev/null
trap '"$BIN/pg_ctl" -D "$W/data" -m immediate stop >/dev/null 2>&1 || true' EXIT
S="$ROOT/supabase"; PR="$S/proposals"
use() { DB="$1"; P="psql -h $W -p 5598 -d $DB -v ON_ERROR_STOP=1 -q"; }
quiet() { $P "$@" >/dev/null 2>"$W/err" || { cat "$W/err"; return 1; }; }
show() { $P "$@" 2>&1 | grep -E "PASS|FAIL|ERROR|ALL CHECKS" | sed 's/^psql:[^ ]* //; s/^NOTICE: *//'; }
pass() { echo "PASS: $1"; }
die() { echo "FAIL: $1"; exit 1; }
# new database with the stub; mode "old" also has Supabase's former automatic grants
fresh() {
  use postgres; quiet -c "create database $1"; use "$1"
  if [ "$roles_made" = 0 ]; then quiet -f "$S/tests/00_stub_supabase.sql"; roles_made=1
  else sed '/^do \$\$ begin$/,/^end \$\$;$/d' "$S/tests/00_stub_supabase.sql" > "$W/stub.sql"; quiet -f "$W/stub.sql"; fi
  if [ "$2" = old ]; then quiet -f "$PR/tests/00_old_default_privileges.sql"; fi
}
migrate() { local f; for f in "$S"/migrations/*.sql; do [[ "$(basename "$f")" > 20261226 ]] && continue;
  if [[ "$(basename "$f")" > "$1" && "$(basename "$f")" < "$2" ]]; then quiet -f "$f"; fi; done; }
propose() { local f; for f in "$PR"/*.sql; do quiet -f "$f"; done; }
schema() { "$BIN/pg_dump" -h "$W" -p 5598 -s "$DB" | grep -vE '^(--|\\(un)?restrict)' | grep -v '^$'; }
roles_made=0

for mode in old new; do
  echo "== existing tests with all proposals applied ($mode default privileges)"
  fresh "suite_$mode" "$mode"; migrate 0 3; propose
  # Proposal 2 rejects rows rewritten into format 1 after the seal, which two fixtures of test 10 do on purpose.
  # They are adjusted in a temporary copy only; the reviewable change is in 10_rls_workflow_after_seal.patch.
  cp "$S/tests/10_rls_workflow_test.sql" "$W/10_rls_workflow_test.sql"
  patch -s "$W/10_rls_workflow_test.sql" "$PR/tests/10_rls_workflow_after_seal.patch"
  for f in "$W/10_rls_workflow_test.sql" "$S"/tests/[23]*.sql; do echo "test: $(basename "$f")"; show -f "$f"; done

  echo "== upgrade of a database with history, then proposals ($mode default privileges)"
  fresh "upg_$mode" "$mode"; migrate 0 20261225
  quiet -v n=1 -f "$PR/tests/10_history.sql"
  migrate 20261225 3
  quiet -v n=2 -f "$PR/tests/10_history.sql"
  propose
  quiet -f "$PR/20261229000001_service_role_privileges.sql"
  quiet -f "$PR/20261229000002_audit_v1_seal.sql"
  show -f "$PR/tests/20_proposals_test.sql"
done

echo "== a broken history is not sealed"
for table in audit_log haccp_record_versions; do
  fresh "broken_$table" old; migrate 0 3; quiet -v n=1 -f "$PR/tests/10_history.sql"
  column=$([ "$table" = audit_log ] && echo action || echo data)
  value=$([ "$table" = audit_log ] && echo "'x'" || echo "'{}'::jsonb")
  quiet -c "alter table public.$table disable trigger user" -c "update public.$table set $column = $value where id = (select min(id) from public.$table)" -c "alter table public.$table enable trigger user"
  before="$(schema)"
  if $P -f "$PR/20261229000002_audit_v1_seal.sql" >/dev/null 2>"$W/err"; then die "tampered $table was sealed"; fi
  grep -q "not sealed" "$W/err" || { cat "$W/err"; die "unexpected error"; }
  [ "$(schema)" = "$before" ] && [ "$($P -tAc "select count(*) from public.audit_log where action='SEAL'")" = 0 ] \
    && pass "tampered $table: seal refused, nothing changed" || die "partial change after refusal"
done

echo "== rollback"
fresh roll old; migrate 0 3; quiet -v n=1 -f "$PR/tests/10_history.sql"
quiet -f "$PR/20261229000001_service_role_privileges.sql"
before="$(schema)"
quiet -f "$PR/20261229000002_audit_v1_seal.sql"; quiet -f "$PR/20261229000003_reject_future_times.sql"
quiet -f "$PR/rollback/20261229000003_reject_future_times.down.sql"
quiet -f "$PR/rollback/20261229000002_audit_v1_seal.down.sql"
quiet -f "$PR/rollback/20261229000001_service_role_privileges.down.sql"
after="$(schema)"
if [ "$after" = "$before" ]; then pass "rolling back proposals 3 and 2 restores the previous schema exactly"
else diff <(echo "$before") <(echo "$after") | head -20; die "schema differs after rollback"; fi
[ "$($P -tAc "set request.jwt.claims='{\"sub\":\"00000000-0000-0000-0000-0000000000a0\",\"aal\":\"aal2\"}'; select public.verify_audit_chain() is null")" = t ] \
  && pass "chain still verifies after rollback (the seal row stays)" || die "chain broken after rollback"
quiet -f "$PR/20261229000002_audit_v1_seal.sql"
[ "$($P -tAc "select count(*) from public.audit_log where action='SEAL'")" = 1 ] && pass "re-applying keeps a single seal" || die "second seal"
quiet -f "$PR/20261229000003_reject_future_times.sql"; pass "the time check can be applied again after its rollback"
