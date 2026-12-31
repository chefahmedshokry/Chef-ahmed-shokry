#!/usr/bin/env bash
# H13/H17: signed external checkpoints and encrypted off-server copies. The "off-server" destination here is a
# local directory: transport to a real second machine is NOT exercised.
set -euo pipefail
DB="$1"; W="$2"; ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
ok() { if [ "$2" = "$3" ]; then echo "PASS: $1"; else echo "FAIL: $1 (got '$2', wanted '$3')"; exit 1; fi; }
run() { if "$@" >/dev/null 2>&1; then echo accepted; else echo refused; fi; }
head -c 32 /dev/urandom > "$W/anchor.key"; export HACCP_ANCHOR_KEY_FILE="$W/anchor.key"
A="$ROOT/tools/haccp_anchor.sh"; log="$W/anchor.log"
psql -d postgres -qc "create database anchored template $DB"
ok 'first checkpoint is anchored' "$(run bash "$A" anchor anchored "$log")" accepted
ok 'second checkpoint chains to the first' "$(run bash "$A" anchor anchored "$log")" accepted
ok 'the log verifies against the database' "$(run bash "$A" verify anchored "$log")" accepted
latest="$(tail -n 1 "$log" | cut -f5)"; head -n 1 "$log" > "$W/short.log"
ok 'removed last lines are detected with the signature kept elsewhere' "$(run bash "$A" verify anchored "$W/short.log" "$latest")" refused
sed '1s/"/ /' "$log" > "$W/edited.log"
ok 'an edited anchor log is detected' "$(run bash "$A" verify anchored "$W/edited.log")" refused
tail -n +2 "$log" > "$W/cut.log"
ok 'a removed anchor line is detected' "$(run bash "$A" verify anchored "$W/cut.log")" refused
head -c 32 /dev/urandom > "$W/other.key"
ok 'a log signed with another key is rejected' "$(HACCP_ANCHOR_KEY_FILE="$W/other.key" run bash "$A" verify anchored "$log")" refused
# a database owner rewrites history consistently (deletes the tail and repoints the head)
psql -d anchored -qtAX -c "set session_replication_role = replica" -c "delete from public.audit_log where id = (select max(id) from public.audit_log)" \
  -c "update private.audit_chain_head set last_id = (select max(id) from public.audit_log), last_hash = (select hash from public.audit_log order by id desc limit 1), row_count = row_count - 1"
ok 'an owner rewrite is detected by the anchors' "$(run bash "$A" verify anchored "$log")" refused
ok 'and no new checkpoint is added over it' "$(run bash "$A" anchor anchored "$log")" refused

if ! command -v age >/dev/null || ! command -v age-keygen >/dev/null; then echo "NOT RUN: encrypted off-server copy (age is not installed)"; exit 0; fi
age-keygen -o "$W/identity" 2>/dev/null; export HACCP_AGE_RECIPIENT="$(age-keygen -y "$W/identity")"
mkdir "$W/offsite"
ok 'an encrypted copy is written to the destination' "$(run bash "$ROOT/tools/haccp_offsite.sh" push "$DB" "$W/offsite")" accepted
f="$(ls "$W/offsite"/*.age)"
ok 'the copy is not a readable dump' "$(head -c 5 "$f" | grep -c PGDMP || true)" 0
psql -d postgres -qc 'create database drill'
ok 'the restore drill passes with the private key' "$(HACCP_AGE_IDENTITY="$W/identity" run bash "$ROOT/tools/haccp_offsite.sh" drill "$f" drill)" accepted
age-keygen -o "$W/wrong" 2>/dev/null; psql -d postgres -qc 'create database drill_wrong'
ok 'another key cannot restore it' "$(HACCP_AGE_IDENTITY="$W/wrong" run bash "$ROOT/tools/haccp_offsite.sh" drill "$f" drill_wrong)" refused
printf 'x' >> "$f"; psql -d postgres -qc 'create database drill_bad'
ok 'a damaged copy is rejected' "$(HACCP_AGE_IDENTITY="$W/identity" run bash "$ROOT/tools/haccp_offsite.sh" drill "$f" drill_bad)" refused
ok 'a missing destination is an error' "$(run bash "$ROOT/tools/haccp_offsite.sh" push "$DB" "$W/not-mounted")" refused
