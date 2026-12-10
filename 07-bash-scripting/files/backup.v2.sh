#!/usr/bin/env bash
# backup.sh: archive a folder into ~/backups
set -euo pipefail
source "$(dirname "$0")/lib.sh"

usage() {
  echo "Usage: $0 SOURCE_DIR" >&2
  exit 2
}

[[ $# -eq 1 ]] || usage
src="$1"
[[ -d "$src" ]] || die "not a folder: $src"

dest="$HOME/backups"
name=$(basename "$src")
archive="$dest/$name-$(date +%F).tar.gz"

mkdir -p "$dest"
tar -czf "$archive.part" -C "$(dirname "$src")" "$name"
tar -tzf "$archive.part" > /dev/null
mv "$archive.part" "$archive"
log "created ${archive##*/}"
