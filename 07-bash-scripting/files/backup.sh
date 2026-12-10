#!/usr/bin/env bash
# backup.sh: archive a folder, keep the newest copies
set -euo pipefail
source "$(dirname "$0")/lib.sh"

dest="${BACKUP_DIR:-$HOME/backups}"
keep="${KEEP:-5}"
dry_run=false

usage() {
  echo "Usage: $0 [-n] SOURCE_DIR" >&2
  exit 2
}

if [[ "${1:-}" = "-n" ]]; then
  dry_run=true
  shift
fi
[[ $# -eq 1 ]] || usage
src="$1"
[[ -d "$src" ]] || die "not a folder: $src"
(( keep >= 1 )) || die "KEEP must be 1 or more"

name=$(basename "$src")
archive="$dest/$name-$(date +%F).tar.gz"

if [[ "$dry_run" = true ]]; then
  log "DRY RUN: would create ${archive##*/}"
else
  mkdir -p "$dest"
  tar -czf "$archive.part" -C "$(dirname "$src")" "$name"
  tar -tzf "$archive.part" > /dev/null
  mv "$archive.part" "$archive"
  log "created ${archive##*/}"
fi

shopt -s nullglob
backups=("$dest/$name"-????-??-??.tar.gz)
if [[ "$dry_run" = true && ! -e "$archive" ]]; then
  backups+=("$archive")
fi
extra=$(( ${#backups[@]} - keep ))
if (( extra > 0 )); then
  for old in "${backups[@]:0:extra}"; do
    if [[ "$dry_run" = true ]]; then
      log "DRY RUN: would remove ${old##*/}"
    else
      rm -- "$old"
      log "removed ${old##*/}"
    fi
  done
fi
