#!/usr/bin/env bash
# errors.sh: count server errors in the web log
set -euo pipefail
logfile="/var/log/coffee/access.log"
count=$(grep ' 500 ' "$logfile" | wc -l)
echo "Server errors: $count"
