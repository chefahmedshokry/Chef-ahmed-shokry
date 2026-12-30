#!/usr/bin/env bash
# Real concurrent sessions (C1, H15, H1, C3). Called by tools/test_supabase.sh after test 40.
set -euo pipefail
DB="$1"
q() { psql -d "$DB" -v ON_ERROR_STOP=1 -qtAX "$@"; }
ok() { if [ "$2" = "$3" ]; then echo "PASS: $1"; else echo "FAIL: $1 (got '$2', wanted '$3')"; exit 1; fi; }
W="$(mktemp -d)"
as() { echo "select set_config('request.jwt.claims', json_build_object('sub', v, 'role', 'authenticated', 'aal', 'aal2')::text, false) from t4.ids where k = '$1'; set role authenticated;"; }

cat > "$W/ins.sql" <<SQL
$(as E)
select t4.mk('other', jsonb_build_object('notes', gen_random_uuid()::text));
SQL
before="$(q -c 'select count(*) from public.haccp_records')"
pgbench -n -c 16 -j 4 -t 25 -f "$W/ins.sql" -d "$DB" >"$W/bench.log" 2>&1 || { cat "$W/bench.log"; echo "FAIL: pgbench"; exit 1; }
ok '400 concurrent inserts all committed' "$(( $(q -c 'select count(*) from public.haccp_records') - before ))" 400
ok 'audit chain has no fork after concurrent READ COMMITTED writers' "$(q -c 'select count(*) from public.verify_integrity()')" 0
ok 'no two audit rows share a predecessor' "$(q -c 'select count(*) from (select prev_hash from public.audit_log group by 1 having count(*) > 1) x')" 0

# REPEATABLE READ with a snapshot taken before another commit must fail, not fork
( { echo "$(as E)"; echo "begin isolation level repeatable read; select count(*) from public.audit_log; select pg_sleep(1.5);";
    echo "select t4.mk('other', '{\"notes\":\"rr late writer\"}'); commit;"; } | psql -d "$DB" -v ON_ERROR_STOP=1 -qtAX -v VERBOSITY=verbose >"$W/rr.log" 2>&1 || true ) &
sleep 0.5
q -c "$(as E) select t4.mk('other', '{\"notes\":\"rr early writer\"}')" >/dev/null
wait
ok 'stale REPEATABLE READ writer is rejected with 40001' "$(grep -c '40001' "$W/rr.log" || true)" 1
ok 'audit chain intact after the REPEATABLE READ attempt' "$(q -c 'select count(*) from public.verify_integrity()')" 0

# two devices editing the same version at once: exactly one wins
rec="$(q -c "$(as E) select t4.mk('other', '{\"notes\":\"race\"}')" | tail -1)"
for n in 1 2 3 4 5 6; do
  ( q -c "$(as E) select public.amend_record('$rec', 1, t4.data('{\"notes\":\"device $n\"}'), 'edit from device $n')" >"$W/a$n" 2>&1 && touch "$W/won$n" || true ) &
done
wait
ok 'exactly one of six concurrent edits of one version wins' "$(ls "$W"/won* | wc -l)" 1
ok 'the five losers got a version conflict' "$(grep -l 'record changed' "$W"/a* | wc -l)" 5

# approval racing an edit: never approves content the reviewer did not see
bad=0
for i in $(seq 1 15); do
  r="$(q -c "$(as E) select t4.mk('other', '{\"notes\":\"approve race $i\"}')" | tail -1)"
  ( q -c "$(as S) select public.review_record('$r', 1, 'approved')" >/dev/null 2>&1 || true ) &
  ( q -c "$(as E) select public.amend_record('$r', 1, t4.data('{\"notes\":\"swapped $i\"}'), 'edit during review')" >/dev/null 2>&1 || true ) &
  wait
  bad=$((bad + $(q -c "select count(*) from public.haccp_records h where id = '$r' and status = 'approved' and not exists (select 1 from public.record_reviews v where v.record_id = h.id and v.version = h.current_version)")))
done
ok 'no unseen version was approved in 15 approve/edit races' "$bad" 0

# the same offline entry sent by two tabs at once is stored once
cid="$(q -c 'select gen_random_uuid()')"
for n in 1 2 3 4; do ( q -c "$(as E) select t4.mk('other', '{\"notes\":\"double send\"}', '$cid')" >/dev/null 2>"$W/d$n" || true ) & done
wait
ok 'one record for four simultaneous sends of one client id' "$(q -c "select count(*) from public.haccp_records where client_id = '$cid'")" 1
ok 'none of the four sends failed' "$(cat "$W"/d? | grep -c ERROR || true)" 0
ok 'history intact after all concurrency tests' "$(q -c 'select count(*) from public.verify_integrity()')" 0
rm -rf -- "$W"
