#!/usr/bin/env bash
# health.sh: quick health check of this server
set -uo pipefail

disk="${DISK_PATH:-/home}"
disk_max="${DISK_MAX:-80}"
mem_min="${MEM_MIN:-200}"
url="${URL:-http://localhost:8080/health}"
failures=0

if [[ -t 1 ]]; then
  green=$'\e[32m' red=$'\e[31m' reset=$'\e[0m'
else
  green="" red="" reset=""
fi

ok() {
  echo "${green}OK${reset}    $*"
}
fail() {
  echo "${red}FAIL${reset}  $*"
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

check_memory() {
  local avail
  avail=$(free -m | awk '/^Mem:/ {print $7}')
  if (( avail > mem_min )); then
    ok "memory: ${avail} MB available"
  else
    fail "memory: only ${avail} MB available"
  fi
}

check_load() {
  local load cores
  read -r load _ < /proc/loadavg
  cores=$(nproc)
  if (( ${load%.*} < cores )); then
    ok "load: $load on $cores cores"
  else
    fail "load: $load on $cores cores"
  fi
}

check_process() {
  if pgrep -f coffee_api > /dev/null; then
    ok "process: coffee_api is running"
  else
    fail "process: coffee_api is not running"
  fi
}

check_http() {
  local code
  code=$(curl -s -o /dev/null -w '%{http_code}' \
    --max-time 5 "$url")
  if [[ "$code" = "200" ]]; then
    ok "http: $code from $url"
  else
    fail "http: $code from $url"
  fi
}

checks=(check_disk check_memory check_load
        check_process check_http)
echo "Health check $(date '+%F %T')"
for check in "${checks[@]}"; do
  "$check"
done

if (( failures > 0 )); then
  echo "$failures check(s) failed"
  exit 1
fi
echo "All checks passed"
