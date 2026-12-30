#!/usr/bin/env bash
# Full logical backup / restore of a HACCP database with verification. Connection comes from the usual PG* variables.
#   tools/haccp_backup.sh backup  <database> <directory>
#   tools/haccp_backup.sh restore <new-empty-database> <directory>
# Backup: pg_dump (custom format), a checkpoint of the audit chain, and SHA-256 sums. Keep a copy off the database host.
set -euo pipefail
cmd="${1:?backup|restore}"; db="${2:?database}"; dir="${3:?directory}"
q() { psql -d "$db" -v ON_ERROR_STOP=1 -qtAX "$@"; }
case "$cmd" in
  backup)
    mkdir -p "$dir"
    [ ! -e "$dir/db.dump" ] || { echo "refusing to overwrite $dir/db.dump" >&2; exit 1; }
    [ "$(q -c 'select count(*) from public.verify_integrity()')" = 0 ] || { echo "integrity problems: fix or investigate first" >&2; exit 1; }
    q -c 'select public.export_checkpoint()' > "$dir/checkpoint.json"
    pg_dump -d "$db" -Fc -f "$dir/db.dump"
    ( cd "$dir" && sha256sum db.dump checkpoint.json > SHA256SUMS )
    echo "backup written to $dir" ;;
  restore)
    ( cd "$dir" && sha256sum -c --quiet SHA256SUMS )
    pg_restore -d "$db" --exit-on-error --single-transaction "$dir/db.dump"
    problems="$(q -v p="$(cat "$dir/checkpoint.json")" <<< "select count(*) from public.verify_checkpoint(:'p'::jsonb);")"
    [ "$problems" = 0 ] || { echo "restored data fails verification ($problems problems)" >&2; exit 1; }
    echo "restore verified" ;;
  *) echo "usage: $0 backup|restore <database> <directory>" >&2; exit 2 ;;
esac
