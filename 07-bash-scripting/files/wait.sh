#!/usr/bin/env bash
# wait.sh: wait for /tmp/ready, 3 tries at most
tries=0
while [[ ! -e /tmp/ready ]]; do
  tries=$((tries + 1))
  if (( tries > 3 )); then
    echo "Giving up after 3 tries" >&2
    exit 1
  fi
  echo "Try $tries: not ready yet"
  sleep 1
done
echo "Ready"
