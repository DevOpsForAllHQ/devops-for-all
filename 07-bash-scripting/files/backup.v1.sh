#!/usr/bin/env bash
# backup.sh: archive a folder into ~/backups
set -euo pipefail

src="$1"
dest="$HOME/backups"
name=$(basename "$src")
archive="$dest/$name-$(date +%F).tar.gz"

mkdir -p "$dest"
tar -czf "$archive" -C "$(dirname "$src")" "$name"
echo "Created $archive"
