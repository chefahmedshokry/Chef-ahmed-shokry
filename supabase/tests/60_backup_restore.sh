#!/usr/bin/env bash
# H17: back up, restore into an empty database, compare row by row, and reject a damaged backup.
set -euo pipefail
DB="$1"; W="$2"; ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
ok() { if [ "$2" = "$3" ]; then echo "PASS: $1"; else echo "FAIL: $1 (got '$2', wanted '$3')"; exit 1; fi; }
print() { psql -d "$1" -qtAX -v ON_ERROR_STOP=1 -c "set timezone = 'UTC'" -c "select t || ' ' || count(*) || ' ' || md5(coalesce(string_agg(j, '|' order by j), '')) from (
  select 'records' t, to_jsonb(x)::text j from public.haccp_records x union all select 'versions', to_jsonb(x)::text from public.haccp_record_versions x
  union all select 'reviews', to_jsonb(x)::text from public.record_reviews x union all select 'capa', to_jsonb(x)::text from public.corrective_actions x
  union all select 'audit', to_jsonb(x)::text from public.audit_log x union all select 'limits', to_jsonb(x)::text from public.critical_limits x) a group by t order by t"; }
bash "$ROOT/tools/haccp_backup.sh" backup "$DB" "$W/bk"
psql -d postgres -qc 'create database restored'
bash "$ROOT/tools/haccp_backup.sh" restore restored "$W/bk"
ok 'restored rows are identical to the source' "$(print restored)" "$(print "$DB")"
ok 'restored database passes the integrity check' "$(psql -d restored -qtAX -c 'select count(*) from public.verify_integrity()')" 0
ok 'row security and grants survive the restore' "$(psql -d restored -qtAX -c "select has_table_privilege('authenticated','public.haccp_records','INSERT')::text || (select relforcerowsecurity::text from pg_class where relname='haccp_records')")" falsetrue
if bash "$ROOT/tools/haccp_backup.sh" backup "$DB" "$W/bk" >/dev/null 2>&1; then r=overwritten; else r=refused; fi
ok 'an existing backup is not overwritten' "$r" refused
cp -R "$W/bk" "$W/bad"; printf 'x' >> "$W/bad/db.dump"; psql -d postgres -qc 'create database restored_bad'
if bash "$ROOT/tools/haccp_backup.sh" restore restored_bad "$W/bad" >/dev/null 2>&1; then r=accepted; else r=rejected; fi
ok 'a damaged backup file is rejected' "$r" rejected
# a rewritten history (older than the checkpoint) is caught by the checkpoint kept outside the database
psql -d restored -qtAX -c "set session_replication_role = replica" -c "delete from public.audit_log where id = (select max(id) from public.audit_log)" \
  -c "update private.audit_chain_head set last_id = (select max(id) from public.audit_log), last_hash = (select hash from public.audit_log order by id desc limit 1), row_count = row_count - 1"
n="$(psql -d restored -qtAX -v p="$(cat "$W/bk/checkpoint.json")" <<< "select count(*) from public.verify_checkpoint(:'p'::jsonb) where problem like 'checkpoint%';")"
ok 'truncating history and repointing the head is detected by the external checkpoint' "$([ "$n" -gt 0 ] && echo detected || echo missed)" detected
