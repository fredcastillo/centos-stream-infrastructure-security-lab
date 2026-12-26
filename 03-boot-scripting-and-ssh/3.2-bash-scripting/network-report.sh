#!/usr/bin/env bash
set -euo pipefail
umask 077
read -r -p 'Nombre del reporte (sin extensión): ' filename
[[ "$filename" =~ ^[a-zA-Z0-9_-]+$ ]] || { printf 'Nombre inválido.\n' >&2; exit 1; }
dest="$HOME/network-reports"
install -d -m 700 "$dest"
report="$dest/$filename.txt"
tmp="$(mktemp "$dest/.network-XXXXXXXX")"
trap 'rm -f -- "$tmp"' EXIT
{
  printf 'Interfaces\n'
  ip -br address
  printf '\nRutas\n'
  ip route
} > "$tmp"
if ! ln -T -- "$tmp" "$report"; then
  printf 'No se pudo crear el reporte. Comprueba el nombre y los permisos.\n' >&2
  exit 1
fi
printf 'Reporte guardado: %s\n' "$report"
