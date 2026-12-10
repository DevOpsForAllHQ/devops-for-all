#!/usr/bin/env bash
# diskwarn.sh: how worried should we be?
used="$1"
if [[ ! "$used" =~ ^[0-9]+$ ]]; then
  echo "Usage: $0 PERCENT" >&2
  exit 1
fi
if (( used >= 90 )); then
  echo "CRITICAL: ${used}% used"
elif (( used >= 75 )); then
  echo "WARNING: ${used}% used"
else
  echo "OK: ${used}% used"
fi
