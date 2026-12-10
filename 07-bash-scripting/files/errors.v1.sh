#!/usr/bin/env bash
# errors.sh: count server errors in the web log
set -eu
logfile="/var/log/coffee/acces.log"
count=$(grep ' 500 ' "$logfile" | wc -l)
echo "Server errors: $count"
