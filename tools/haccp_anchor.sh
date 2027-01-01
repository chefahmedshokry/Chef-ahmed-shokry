#!/usr/bin/env bash
# External anchoring of the audit chain. Run it from a machine (or account) that the database owner does NOT control.
#   tools/haccp_anchor.sh anchor <database> <anchor-log>   append a signed checkpoint after checking all earlier ones
#   tools/haccp_anchor.sh verify <database> <anchor-log> [latest-signature]
#       check the log and every checkpoint; only the signature kept elsewhere reveals removed last lines
# HACCP_ANCHOR_KEY_FILE: file holding the signing key (never store it on the database host).
# Prints the latest signature: send it somewhere append-only (WORM bucket, a second person's mailbox).
set -euo pipefail
cmd="${1:?anchor|verify}"; db="${2:?database}"; log="${3:?anchor log}"
: "${HACCP_ANCHOR_KEY_FILE:?set HACCP_ANCHOR_KEY_FILE}"
[ -s "$HACCP_ANCHOR_KEY_FILE" ] || { echo "empty or missing key file" >&2; exit 1; }
q() { psql -d "$db" -v ON_ERROR_STOP=1 -qtAX "$@"; }
sign() { python3 -I -c 'import hmac,hashlib,sys; print(hmac.new(open(sys.argv[1],"rb").read(), sys.stdin.buffer.read(), hashlib.sha256).hexdigest())' "$HACCP_ANCHOR_KEY_FILE"; }

check_log() {   # every line: seq <tab> time <tab> previous-mac <tab> checkpoint-json <tab> mac
  local n=0 prev=start seq at before json mac
  [ -e "$log" ] || return 0
  while IFS=$'\t' read -r seq at before json mac || [ -n "$seq" ]; do
    n=$((n + 1))
    [ "$seq" = "$n" ] && [ "$before" = "$prev" ] && [ "$mac" = "$(printf '%s\t%s\t%s\t%s' "$seq" "$at" "$before" "$json" | sign)" ] \
      || { echo "anchor log is damaged or forged at line $n" >&2; return 1; }
    prev="$mac"
    problems="$(q -v p="$json" <<< "select count(*) from public.verify_checkpoint(:'p'::jsonb);")"
    [ "$problems" = 0 ] || { echo "database no longer matches the checkpoint of $at ($problems problems)" >&2; return 1; }
  done < "$log"
}

case "$cmd" in
  anchor)
    check_log
    [ "$(q -c 'select count(*) from public.verify_integrity()')" = 0 ] || { echo "integrity problems: not anchoring" >&2; exit 1; }
    seq=$(( $( [ -e "$log" ] && wc -l < "$log" || echo 0 ) + 1 ))
    prev=start; [ "$seq" = 1 ] || prev="$(tail -n 1 "$log" | cut -f5)"
    line="$(printf '%s\t%s\t%s\t%s' "$seq" "$(date -u +%FT%TZ)" "$prev" "$(q -c 'select public.export_checkpoint()')")"
    mac="$(printf '%s' "$line" | sign)"
    printf '%s\t%s\n' "$line" "$mac" >> "$log"
    echo "anchored $seq $mac" ;;
  verify)
    [ -s "$log" ] || { echo "no anchor log" >&2; exit 1; }
    check_log
    [ -z "${4:-}" ] || [ "$(tail -n 1 "$log" | cut -f5)" = "$4" ] || { echo "the log does not end with the expected signature: lines were removed, or the kept signature is not the latest one" >&2; exit 1; }
    echo "verified $(wc -l < "$log") checkpoints; latest $(tail -n 1 "$log" | cut -f5)" ;;
  *) echo "usage: $0 anchor|verify <database> <anchor-log>" >&2; exit 2 ;;
esac
