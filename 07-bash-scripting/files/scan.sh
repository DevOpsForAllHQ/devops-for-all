#!/usr/bin/env bash
# scan.sh: skip folders, stop at the first empty file
for item in ~/site/*; do
  if [[ -d "$item" ]]; then
    continue
  fi
  if [[ ! -s "$item" ]]; then
    echo "Empty file: $item"
    break
  fi
  echo "OK: $item"
done
