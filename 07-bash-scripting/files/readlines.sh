#!/usr/bin/env bash
# readlines.sh: read a file, one line at a time
while IFS= read -r line; do
  echo "Server: $line"
done < servers.txt
