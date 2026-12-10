#!/bin/bash
# down.sh: one alert per server that is down
set -o pipefail
api=${1:-localhost:8080}
curl -fsS "$api/servers" |
  jq -r '.servers[] | select(.status == "down")
    | "\(.name) \(.ip)"' |
while read -r name ip; do
  echo "ALERT: $name ($ip) is down"
done || { echo "ERROR: no answer from $api"; exit 1; }
