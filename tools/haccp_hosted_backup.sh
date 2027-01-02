#!/usr/bin/env bash
# Logical backup / restore of a Supabase project through the Supabase CLI (needs Docker), with verification.
#   tools/haccp_hosted_backup.sh backup  <db-url> <new-directory>
#   tools/haccp_hosted_backup.sh restore <db-url-of-an-EMPTY-disposable-target> <directory>
# Both refuse anything but the local stack or the project named by HACCP_STAGING_REF (tools/haccp_guard.mjs).
# The directory holds account data, including password hashes and TOTP secrets: never upload it unencrypted.
# The connection URL is visible in the process list: run on a single-user machine or an ephemeral runner.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
cmd="${1:?backup|restore}"; url="${2:?database url}"; dir="${3:?directory}"
node "$ROOT/haccp_guard.mjs" db "$url" >/dev/null
unset PGHOST PGHOSTADDR PGPORT PGUSER PGDATABASE PGSERVICE
umask 077
q() { psql "$url" -X -v ON_ERROR_STOP=1 -qtA "$@"; }
haccp_installed() { [ "$(q -c "select to_regprocedure('public.export_checkpoint()') is not null")" = t ]; }
case "$cmd" in
  backup)
    [ ! -e "$dir" ] || { echo "refusing to overwrite $dir" >&2; exit 1; }
    mkdir -p "$dir"
    if haccp_installed; then
      [ "$(q -c 'select count(*) from public.verify_integrity()')" = 0 ] || { echo "integrity problems: not backing up" >&2; exit 1; }
      q -c 'select public.export_checkpoint()' > "$dir/checkpoint.json"
    fi
    supabase db dump --db-url "$url" -f "$dir/roles.sql" --role-only
    supabase db dump --db-url "$url" -f "$dir/schema.sql"
    # as in Supabase's backup guide: these Storage-owned tables cannot be written back by the postgres role
    supabase db dump --db-url "$url" -f "$dir/data.sql" --use-copy --data-only -x storage.buckets_vectors -x storage.vector_indexes
    q -f "$ROOT/haccp_fingerprint.sql" > "$dir/fingerprint.txt"
    ( cd "$dir" && sha256sum -- * > SHA256SUMS )
    echo "backup written" ;;
  restore)
    ( cd "$dir" && sha256sum -c --quiet SHA256SUMS )
    [ "$(q -c "select count(*) from pg_tables where schemaname in ('public','private')")" = 0 ] || { echo "target is not empty: refusing" >&2; exit 1; }
    # A new Supabase database grants every new object to the API roles. The dump only lists what the source granted,
    # so without this, functions and tables the source had locked down come back callable by anon.
    psql "$url" -X -q -v ON_ERROR_STOP=1 --single-transaction \
      -c 'alter default privileges for role postgres in schema public revoke all on tables from anon, authenticated, service_role' \
      -c 'alter default privileges for role postgres in schema public revoke all on sequences from anon, authenticated, service_role' \
      -c 'alter default privileges for role postgres in schema public revoke all on functions from anon, authenticated, service_role' \
      -f "$dir/schema.sql" \
      -c 'set session_replication_role = replica' -f "$dir/data.sql" >/dev/null
    # the dump leaves out the auth schema, so the trigger HACCP puts on it is recreated here
    q <<'SQL'
do $$ begin
  if to_regprocedure('public.handle_new_user()') is not null then
    drop trigger if exists on_auth_user_created on auth.users;
    create trigger on_auth_user_created after insert on auth.users for each row execute function public.handle_new_user();
  end if;
end $$;
SQL
    if [ -e "$dir/checkpoint.json" ]; then
      problems="$(q -v p="$(cat "$dir/checkpoint.json")" <<< "select count(*) from public.verify_checkpoint(:'p'::jsonb);")"
      [ "$problems" = 0 ] || { echo "restored data fails verification ($problems problems)" >&2; exit 1; }
    fi
    q -f "$ROOT/haccp_fingerprint.sql" > "$dir/fingerprint.restored.txt"
    diff "$dir/fingerprint.txt" "$dir/fingerprint.restored.txt" >&2 || { echo "restored database differs from the source (rows, grants, policies or triggers)" >&2; exit 1; }
    echo "restore verified" ;;
  *) echo "usage: $0 backup|restore <db-url> <directory>" >&2; exit 2 ;;
esac
