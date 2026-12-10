#!/usr/bin/env bash
# check.sh: is this path a folder or a file?
path="$1"
if [[ -d "$path" ]]; then
  echo "$path is a folder"
elif [[ -f "$path" ]]; then
  echo "$path is a file"
else
  echo "$path: not a file or a folder"
fi
