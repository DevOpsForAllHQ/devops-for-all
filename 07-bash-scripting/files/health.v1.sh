#!/usr/bin/env bash
# health.sh: quick health check of this server
set -uo pipefail

disk="${DISK_PATH:-/home}"
disk_max="${DISK_MAX:-80}"
failures=0

ok() {
  echo "OK    $*"
}
fail() {
  echo "FAIL  $*"
  failures=$((failures + 1))
}

check_disk() {
  local used
  used=$(df -P "$disk" | awk 'NR==2 {print $5}' |
    tr -d '%')
  if (( used < disk_max )); then
    ok "disk: ${used}% used on $disk"
  else
    fail "disk: ${used}% used on $disk, limit ${disk_max}%"
  fi
}

check_disk
if (( failures > 0 )); then
  exit 1
fi
