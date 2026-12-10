#!/usr/bin/env bash
disk=91
if [[ $disk -ge 90 ]]; then
  echo "CRITICAL"
fi

for server in web-1 web-2; do
  echo "Checking $server"
done
