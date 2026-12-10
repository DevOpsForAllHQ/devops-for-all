#!/usr/bin/env bash
# report.sh: traffic summary for Lina
logfile="/var/log/coffee/access.log"
total=$(wc -l < "$logfile")
errors=$(grep -cE ' (404|500) ' "$logfile")

cat <<EOF
Traffic report for Corner Coffee
Requests: $total
Errors:   $errors

Top 5 visitors:
EOF
cut -d' ' -f1 "$logfile" | sort | uniq -c |
  sort -rn | head -n 5
