#!/usr/bin/env bash
# tmpdemo.sh: always clean up, even after a failure
set -euo pipefail

workdir=$(mktemp -d)
cleanup() {
  rm -rf "$workdir"
  echo "Cleaned up $workdir"
}
trap cleanup EXIT

echo "Working in $workdir"
cp "$HOME/site/menu.txt" "$workdir/"
ls "$workdir"
cp "$HOME/site/prices.txt" "$workdir/"
echo "This line never runs"
