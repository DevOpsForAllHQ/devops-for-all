#!/usr/bin/env bash
# ports.sh: look things up by name
declare -A port
port[web]=80
port[db]=5432
port[cache]=6379

echo "db listens on ${port[db]}"
for name in "${!port[@]}"; do
  echo "$name -> ${port[$name]}"
done
