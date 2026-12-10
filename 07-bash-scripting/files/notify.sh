#!/usr/bin/env bash
# notify.sh: send a message to the team's notify API
set -euo pipefail
api="http://localhost:8080/api/notify"
text="${1:?Usage: notify.sh MESSAGE}"

body=$(jq -n --arg text "$text" '{text: $text}')
curl -fsS --max-time 5 \
  -H 'Content-Type: application/json' \
  -d "$body" "$api"
