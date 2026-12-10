#!/usr/bin/env bash
set -euo pipefail

backup() {
  local src="$1" dest
  dest="/backups/$(basename "$src")-$(date +%F).tar.gz"
  tar -czf "$dest" "$src"
  echo "Saved $dest"
}

if [[ $# -eq 0 ]]; then
  echo "Usage: $0 DIR..." >&2
  exit 1
fi

mkdir -p /backups
failed=0
for dir in "$@"; do
  if [[ -d "$dir" ]]; then
    backup "$dir"
  else
    echo "Skipping $dir: not a directory" >&2
    failed=1
  fi
done
exit "$failed"
