#!/usr/bin/env bash
set -euo pipefail
source_dir="${SYNC_SOURCE:-$HOME/sync_folder/}"
target="${SYNC_TARGET:-labuser@192.168.56.11:sync_folder_backup/}"
[[ -d "$source_dir" ]] || { printf 'Origen inexistente.\n' >&2; exit 1; }
rsync -avz -e 'ssh -o BatchMode=yes -o StrictHostKeyChecking=yes' -- "$source_dir" "$target"
