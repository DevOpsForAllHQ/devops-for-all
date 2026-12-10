#!/usr/bin/env bash
# notify.sh: send a message to the team's notify API
set -euo pipefail
api="http://localhost:8080/api/notify"
text="${1:?Usage: notify.sh MESSAGE}"

curl -fsS --max-time 5 \
  -H 'Content-Type: application/json' \
  -d "{\"text\": \"$text\"}" "$api"
