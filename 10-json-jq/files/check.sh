#!/bin/bash
# check.sh: is this server up?
host=$1
state=$(jq -r --arg h "$host" \
  '.servers[] | select(.name == $h) | .status' \
  servers.json)
if [ "$state" = "up" ]; then
  echo "$host is up"
else
  echo "$host is ${state:-unknown}"
fi
