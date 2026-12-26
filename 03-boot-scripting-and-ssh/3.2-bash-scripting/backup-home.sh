#!/usr/bin/env bash
set -euo pipefail
umask 077
source_dir="$(realpath -- "${1:-$HOME}")"
dest="$(realpath -- "${2:-/var/tmp}")"
[[ -d "$source_dir" && -d "$dest" && -w "$dest" ]] || { printf 'Revisa origen y destino.\n' >&2; exit 1; }
if [[ "$source_dir" == / || "$dest" == "$source_dir" || "$dest" == "$source_dir/"* ]]; then
  printf 'El destino debe estar fuera del origen.\n' >&2
  exit 1
fi
stamp="$(date '+%Y%m%d-%H%M%S')"
archive="$(mktemp --suffix=.tar.gz "$dest/backup-$stamp-XXXXXXXX")"
trap 'rm -f -- "$archive"' EXIT
tar -czf "$archive" -C "$(dirname -- "$source_dir")" -- "$(basename -- "$source_dir")"
tar -tzf "$archive" >/dev/null
trap - EXIT
printf 'Respaldo: %s\n' "$archive"
