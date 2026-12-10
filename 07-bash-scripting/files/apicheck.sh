#!/usr/bin/env bash
# apicheck.sh: which services are down?
set -euo pipefail
api="http://localhost:8080"

json=$(curl -fsS --max-time 5 "$api/api/status")
down=$(echo "$json" |
  jq -r '.services[] | select(.state != "up") | .name')

if [[ -n "$down" ]]; then
  echo "Down: $down"
  exit 1
fi
echo "All services are up"
