#!/usr/bin/env bash
# arr.sh: a list of servers
servers=(web-1 web-2 db-1)
echo "First: ${servers[0]}"
echo "All:   ${servers[*]}"
echo "Count: ${#servers[@]}"

servers+=(cache-1)
echo "Count: ${#servers[@]}"
echo "Two:   ${servers[*]:0:2}"

for server in "${servers[@]}"; do
  echo "checking $server"
done
