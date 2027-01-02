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
recreate_trigger="$(cat <<'SQL'
do $$ begin
  if to_regprocedure('public.handle_new_user()') is not null then
    drop trigger if exists on_auth_user_created on auth.users;
    create trigger on_auth_user_created after insert on auth.users for each row execute function public.handle_new_user();
  end if;
end $$;
SQL
)"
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
    # HACCP_RESTORE_DRY_RUN=1 runs the same statements and checks in one transaction and rolls it back.
    # Sequence values already present in the target (auth) are the one thing a rollback does not undo.
    revoke=()
    for kind in tables sequences functions; do
      revoke+=(-c "alter default privileges for role postgres in schema public revoke all on $kind from anon, authenticated, service_role")
    done
    if [ "${HACCP_RESTORE_DRY_RUN:-0}" = 1 ]; then
      work="$(mktemp -d)"; trap 'rm -rf "$work"' EXIT
      printf '%s\n' "$recreate_trigger" > "$work/trigger.sql"
      checkpoint="$( [ -e "$dir/checkpoint.json" ] && cat "$dir/checkpoint.json" || true )"
      { if [ -n "$checkpoint" ]; then printf '\\o %s\nselect count(*) from public.verify_checkpoint(:%s::jsonb);\n' "$work/problems" "'p'"; else echo "\\! echo 0 > $work/problems"; fi
        printf '\\o %s\n\\i %s\n\\o\n' "$work/fingerprint" "$ROOT/haccp_fingerprint.sql"; } > "$work/verify.sql"
      psql "$url" -X -qtA -v ON_ERROR_STOP=1 -v p="$checkpoint" -c 'begin' "${revoke[@]}" -f "$dir/schema.sql" \
        -c 'set session_replication_role = replica' -f "$dir/data.sql" -c 'reset all' \
        -f "$work/trigger.sql" -f "$work/verify.sql" -c 'rollback' >/dev/null
      [ "$(cat "$work/problems")" = 0 ] || { echo "restored data fails verification" >&2; exit 1; }
      diff "$dir/fingerprint.txt" "$work/fingerprint" >&2 || { echo "restored database differs from the source (rows, grants, policies or triggers)" >&2; exit 1; }
      [ "$(q -c "select count(*) from pg_tables where schemaname in ('public','private')")" = 0 ] || { echo "dry run left tables behind" >&2; exit 1; }
      echo "restore dry run verified; target left empty"
      exit 0
    fi
    # A new Supabase database grants every new object to the API roles. The dump only lists what the source granted,
    # so without this, functions and tables the source had locked down come back callable by anon.
    psql "$url" -X -q -v ON_ERROR_STOP=1 --single-transaction "${revoke[@]}" \
      -f "$dir/schema.sql" \
      -c 'set session_replication_role = replica' -f "$dir/data.sql" >/dev/null
    # the dump leaves out the auth schema, so the trigger HACCP puts on it is recreated here
    q <<< "$recreate_trigger"
    if [ -e "$dir/checkpoint.json" ]; then
      problems="$(q -v p="$(cat "$dir/checkpoint.json")" <<< "select count(*) from public.verify_checkpoint(:'p'::jsonb);")"
      [ "$problems" = 0 ] || { echo "restored data fails verification ($problems problems)" >&2; exit 1; }
    fi
    q -f "$ROOT/haccp_fingerprint.sql" > "$dir/fingerprint.restored.txt"
    diff "$dir/fingerprint.txt" "$dir/fingerprint.restored.txt" >&2 || { echo "restored database differs from the source (rows, grants, policies or triggers)" >&2; exit 1; }
    echo "restore verified" ;;
  *) echo "usage: $0 backup|restore <db-url> <directory>" >&2; exit 2 ;;
esac
