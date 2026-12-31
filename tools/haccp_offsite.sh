#!/usr/bin/env bash
# Encrypted backup to another machine, and the restore drill. Connection comes from the usual PG* variables.
#   tools/haccp_offsite.sh push  <database> <destination>      destination: a mounted directory or rsync target host:/path
#   tools/haccp_offsite.sh drill <file.age> <new-empty-database>
# push needs HACCP_AGE_RECIPIENT (public key; the server cannot decrypt its own backups).
# drill needs HACCP_AGE_IDENTITY (private key file, kept away from the database host).
# Nothing is ever overwritten or deleted here: retention belongs to the destination (object lock / lifecycle rule).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
cmd="${1:?push|drill}"
work="$(mktemp -d)"; trap 'rm -rf -- "$work"' EXIT
case "$cmd" in
  push)
    db="${2:?database}"; dest="${3:?destination}"
    : "${HACCP_AGE_RECIPIENT:?set HACCP_AGE_RECIPIENT}"
    name="haccp-$(date -u +%Y%m%dT%H%M%SZ)-$$.tar.age"
    bash "$ROOT/haccp_backup.sh" backup "$db" "$work/bk" >/dev/null
    tar -C "$work/bk" -cf - db.dump checkpoint.json SHA256SUMS | age -r "$HACCP_AGE_RECIPIENT" -o "$work/$name"
    ( cd "$work" && sha256sum "$name" > "$name.sha256" )
    case "$dest" in
      *:*) rsync --ignore-existing --checksum "$work/$name" "$work/$name.sha256" "$dest/" ;;
      *)  [ -d "$dest" ] || { echo "destination $dest is not mounted" >&2; exit 1; }
          cp -n "$work/$name" "$work/$name.sha256" "$dest/"
          ( cd "$dest" && sha256sum -c --quiet "$name.sha256" ) ;;
    esac
    echo "pushed $name" ;;
  drill)
    file="${2:?backup file}"; db="${3:?new empty database}"
    : "${HACCP_AGE_IDENTITY:?set HACCP_AGE_IDENTITY}"
    ( cd "$(dirname "$file")" && sha256sum -c --quiet "$(basename "$file").sha256" )
    mkdir "$work/bk"
    age -d -i "$HACCP_AGE_IDENTITY" "$file" | tar -C "$work/bk" -xf -
    bash "$ROOT/haccp_backup.sh" restore "$db" "$work/bk"
    echo "drill passed for $(basename "$file")" ;;
  *) echo "usage: $0 push <database> <destination> | drill <file.age> <database>" >&2; exit 2 ;;
esac
